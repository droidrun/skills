import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
NATIVE = ('onboarding', 'mobile-tasks')
PROMPTS = {
    'get-started': (
        'Get started with Mobilerun',
        'Find a device and get started with an agent task.',
        ['list_devices'],
    ),
    'run-and-follow-task': (
        'Run and follow a device task',
        'Start a task and follow it through to its result.',
        ['list_devices', 'get_device', 'run_task', 'get_task_status', 'get_task_summary'],
    ),
    'check-existing-task': (
        'Investigate tasks',
        'Find a task, follow its status, and retrieve or investigate its result.',
        ['get_task_status', 'get_task_summary'],
    ),
}


class PublicMcpSkillsTest(unittest.TestCase):
    def read(self, path):
        self.assertTrue(path.is_file(), f'Missing {path.relative_to(ROOT)}')
        return path.read_text(encoding='utf-8')

    def frontmatter(self, path):
        # Structural check only. The MCP consumer tests parsing with real YAML.
        text = self.read(path)
        self.assertTrue(text.startswith('---\n'), path)
        self.assertIn('\n---\n', text[4:], path)
        header, body = text[4:].split('\n---\n', 1)
        header = '\n'.join(line for line in header.splitlines() if not line.startswith('#'))
        parts = re.split(r'\n(?=[A-Za-z]+:)', header)
        fields = {}
        for part in parts:
            key, sep, value = part.partition(':')
            self.assertTrue(sep and value.strip(), (path, key))
            self.assertNotIn(key, fields, path)
            fields[key] = value.strip()
        self.assertTrue(body.strip(), path)
        return fields, body

    def test_portable_skill_packaging(self):
        workflow = self.read(ROOT / '.github/workflows/package-skills.yml')
        step = re.search(r'(?m)^      - name: Package skills\n        run: \|\n((?: {10}[^\n]*\n|\n)+)', workflow)
        self.assertIsNotNone(step, 'Missing the workflow packaging script')
        with tempfile.TemporaryDirectory() as directory:
            scratch = Path(directory)
            for name in (*NATIVE, 'mcp-prompts'):
                shutil.copytree(ROOT / name, scratch / name)
            result = subprocess.run(
                ['bash', '-e', '-c', textwrap.dedent(step[1])],
                cwd=scratch, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual({p.name for p in scratch.glob('*.skill')},
                             {'onboarding.skill', 'mobile-tasks.skill'})
            for name in NATIVE:
                with self.subTest(archive=name), ZipFile(scratch / f'{name}.skill') as archive:
                    self.assertIsNone(archive.testzip())
                    expected = {'SKILL.md', 'LICENSE'}
                    if name == 'mobile-tasks':
                        expected |= {f'references/{ref}.md' for ref in ('tasks', 'device-controls', 'features')}
                    self.assertLessEqual(expected, set(archive.namelist()))

        for name in NATIVE:
            with self.subTest(skill=name):
                fields, _ = self.frontmatter(ROOT / name / 'SKILL.md')
                self.assertEqual(set(fields), {'name', 'description'})
                self.assertEqual(fields['name'], name)
                self.assertIn('MIT License', self.read(ROOT / name / 'LICENSE'))

    def test_portable_connection_guidance(self):
        _, body = self.frontmatter(ROOT / 'onboarding' / 'SKILL.md')
        for pattern in (
            r'`list_devices`.{0,200}empty list means \*\*connected',
            r'`list_devices` is not exposed.{0,200}unverified',
            r'(?mi)^.*hosted OAuth.*browser.*$',
            r'(?mi)^.*local .*bridge.*credential.*$',
            r'(?mi)^.*do not.*browser sign-in.*bridge.*$',
            r'(?mi)^.*no-spend.*without live calls.*phone creation.*task execution.*$',
            r'(?i)keep an explicit iOS choice',
            r'`create_device` is exposed',
            r'obtain approval before creating',
            r'5 minutes or 10 calls',
            r'`mobile-tasks`',
        ):
            self.assertRegex(body, pattern)
        remote = re.search(r'(?m)^- \*\*Temporary remote test bridge:\*\* ([^\n]+(?:\n[ \t]+[^\n]+)*)', body)
        self.assertIsNotNone(remote, 'Missing temporary remote bridge recovery guidance')
        recovery = ' '.join(remote[1].lower().split())
        self.assertRegex(recovery, r'\b(?:check|verify|test|confirm)\b[^.!?;]*\b(?:endpoint|url)\b')
        self.assertRegex(recovery, r'\b(?:availability|available|reachable|reachability|responds)\b')
        auth = r'\b(?:sign[- ]?in|log[- ]?in|oauth|(?:browser|client) auth\w*|(?:client )?api keys?)\b'
        # A denial can cover a list of credentials, but must not hide a new instruction.
        auth_list = rf'{auth}(?:\s+(?:and|or)\s+(?:an? |browser )?{auth})*'
        no_auth = (
            rf"\b(?:rather than|instead of|without|avoid|skip|never|do not|don't)\s+"
            rf"(?:(?:ask(?:ing)? for|us(?:e|ing)|requir(?:e|ing)|complet(?:e|ing))\s+)?"
            rf'(?:an? |browser )?{auth_list}'
            rf'|\bno (?:browser )?{auth_list}'
            rf'|{auth_list} (?:is|are) not (?:needed|required)\b'
        )
        self.assertRegex(recovery, no_auth, 'Describe the no-client-auth case')
        self.assertNotRegex(re.sub(no_auth, '', recovery), auth,
                            'Do not require sign-in or a client API key for the remote test bridge')
        self.assertNotRegex(body, r'/api/mcp/|localhost:|MOBILERUN_CLOUD_API_KEY')

    def test_reference_links_and_task_limits(self):
        bundle = ROOT / 'mobile-tasks'
        reference_names = {'tasks.md', 'device-controls.md', 'features.md'}
        self.assertEqual({p.name for p in (bundle / 'references').glob('*.md')}, reference_names)
        for name in NATIVE:
            skill = ROOT / name
            for path in skill.rglob('*.md'):
                text = self.read(path)
                self.assertNotRegex(text, r'\{\{[#^/]')
                for link in re.findall(r'\]\(([^)]+)\)', text):
                    url = urlsplit(link)
                    if not (url.scheme or url.netloc) and url.path:
                        target = (path.parent / url.path).resolve()
                        self.assertTrue(target.is_relative_to(skill), (path, link))
                        self.assertTrue(target.is_file(), (path, link))

        main = self.read(bundle / 'SKILL.md')
        self.assertEqual(set(re.findall(r'\]\(references/(.+?\.md)\)', main)), reference_names)
        self.assertRegex(main, r'Before .*`run_task`.*check.*exposed')
        self.assertRegex(main, r'(?mi)^.*check.*exposed.*optional write')
        self.assertIn('5 minutes or 10 calls', self.read(bundle / 'references/device-controls.md'))
        tasks = self.read(bundle / 'references/tasks.md')
        submission = re.search(r'(?ms)^2\. (.+?)(?=\n3\. )', tasks)
        self.assertIsNotNone(submission, 'Missing task submission guidance')
        instruction = ' '.join(submission[1].lower().split())
        self.assertRegex(instruction,
                         r'`run_task`[^.!?;]*\b(?:once|one time)\b'
                         r'|\b(?:one|single) `run_task` (?:call|submission)\b')
        # Look for repetition of the operation, regardless of what's being submitted.
        repeat = (r'\b(?:re[- ]?submit|repeat (?:it|the (?:task|submission|call)))\b'
                  r'|\b(?:submit|call|invoke|run|make|do it)\b'
                  r'(?:(?!\b(?:and|but|then)\b)[^.!?;,])*?'
                  r'\b(?:twice|second|again)\b')
        no_repeat = rf"\b(?:do not|don't|never|avoid) (?:{repeat})"
        self.assertRegex(instruction, rf'{no_repeat}|\bwait\b', 'Tell the reader not to immediately resubmit')

        retry = r'\b(?:retry(?:ing)?|re[- ]?submit(?:ting)?|re[- ]?send(?:ing)?)\b'
        check_status = (r'\b(?:check|inspect|verify|list)\b[^.!?;,]*?\b(?:status|tasks?)\b'
                        r'|\b(?:use|call) `(?:list_tasks|get_task_status)`')
        # A retry mentioned as the boundary for a status check is not a retry instruction.
        before_retry = rf'\bbefore (?:you )?{retry}'
        gated_retry = (rf'(?:{check_status})[^.!?;,]*?{before_retry}'
                       rf'|{before_retry}[^.!?;,]*,\s*(?:{check_status})')
        unresolved = r"\b(?:time[- ]?outs?|tim(?:e[sd]?|ing) out|errors?|no (?:response|reply)|(?:does not|doesn't) respond)\b"
        no_retry = rf"\b(?:do not|don't|never|avoid) (?:immediately |automatically )?{retry}"
        for clause in re.split(r'(?<=[.!?])\s+|\n(?=\n|\d+\. )', tasks.lower()):
            if re.search(unresolved, clause):
                candidate = re.sub(gated_retry, '', ' '.join(clause.split()))
                self.assertNotRegex(re.sub(no_retry, '', candidate), retry,
                                    'Check for an existing task before retrying an uncertain submission')

        instruction = re.sub(gated_retry, '', instruction)
        self.assertNotRegex(re.sub(no_repeat, '', instruction), repeat,
                            'Do not submit a second task during the initial submission')
        self.assertRegex(tasks, r'terminal status \(`completed`, `failed`, or `cancelled`\)')
        self.assertRegex(tasks, r'On `paused`, stop polling.*do not automatically resubmit or resume')

    def test_workflow_template_contract(self):
        directory = ROOT / 'mcp-prompts'
        self.assertEqual({p.stem for p in directory.glob('*.md')}, set(PROMPTS))
        for name, (title, description, tools) in PROMPTS.items():
            with self.subTest(prompt=name):
                fields, _ = self.frontmatter(directory / f'{name}.md')
                self.assertEqual(set(fields), {'name', 'title', 'description', 'requiredTools'})
                self.assertEqual(fields['name'], name)
                self.assertEqual(fields['title'], title)
                self.assertEqual(fields['description'], description)
                self.assertEqual([line.strip() for line in fields['requiredTools'].splitlines()],
                                 ['- ' + tool for tool in tools])
        self.assertIn('Copyright 2026 droidrun GmbH', self.read(directory / 'LICENSE'))
