import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
MCP = ROOT / 'mcp'
MCP_SKILLS = MCP / 'shared'
SKILLS = sorted(path.parent for path in MCP.glob('*/*/SKILL.md'))


class PublicMcpSkillsTest(unittest.TestCase):
    def test_routines_skill_uses_cloud_ui(self):
        fields, body = self.frontmatter(MCP_SKILLS / 'routines/SKILL.md')
        self.assertEqual(fields['name'], 'routines')
        self.assertIn('https://cloud.mobilerun.ai/routines', body)
        self.assertNotIn('create_flow', body)
        for phrase in ('list_workflow_resources_flow', 'get_workflow_resource_flow', 'Soon'):
            self.assertIn(phrase, body)
        self.assertIn('Do not assemble a routine from', body)
        self.assertIn('App, device and platform event triggers are Soon', body)
        self.assertRegex(body, r'Pause[^\n]*`manage_flow_update`[^\n]*`enabled: false`')
        self.assertRegex(body, r'[Rr]esume[^\n]*`enabled: true`')
        self.assertNotIn('manage_flow_activate', body)

    def test_goal_scope_supervision_and_credential_guidance(self):
        tasks = self.read(MCP_SKILLS / 'mobile-tasks/references/tasks.md')
        credentials = self.read(MCP_SKILLS / 'secure-credentials/SKILL.md')
        for phrase in ('one task per goal', 'end goal, context, constraints and done criteria',
                       'Before:', 'After:', 'UberX', '`outputSchema`',
                       'stuck, asks a question, or fails'):
            self.assertIn(phrase, tasks)
        for phrase in ('never credential values', 'optional `packageName` filter',
                       'credentials: [{packageName:', 'save one', 'Never ask the user to paste'):
            self.assertIn(phrase, credentials)
        self.assertNotIn('If `run_task` exposes `credentials`', credentials)

    def test_profile_layout(self):
        profiles = {'agent-only', 'claude', 'cursor', 'full', 'muse', 'no-commerce',
                    'openai', 'openclaw', 'readonly'}
        self.assertEqual({path.name for path in MCP.iterdir() if path.is_dir()},
                         profiles | {'shared'})
        for profile in profiles:
            self.assertTrue((MCP / profile / 'README.md').is_file(), profile)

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

    def test_portable_skill_metadata_and_notices(self):
        self.assertIn(MCP_SKILLS / 'mobilerun', SKILLS, 'Missing the MCP capability map')
        for skill in SKILLS:
            with self.subTest(skill=skill.relative_to(MCP)):
                fields, _ = self.frontmatter(skill / 'SKILL.md')
                self.assertEqual(set(fields), {'name', 'description'})
                self.assertEqual(fields['name'], skill.name)
                self.assertLessEqual(len(fields['description']), 1024)
                self.assertIn('MIT License', self.read(skill / 'LICENSE'))

    def test_native_skills_declare_the_openai_mcp_dependency(self):
        # Structural check for the shared, dependency-only YAML shape.
        for skill in (path for path in SKILLS if path.parent == MCP_SKILLS):
            with self.subTest(skill=skill.name):
                declaration = skill / 'agents/openai.yaml'
                self.assertRegex(self.read(declaration),
                                 r'\Adependencies:\n  tools:\n    - type: "mcp"\n'
                                 r'      value: "mobilerun"\n      description: "[^"\n]+"\n'
                                 r'      transport: "streamable_http"\n'
                                 r'      url: "https://cloud\.mobilerun\.ai/api/mcp/openai"\n\Z')

    def test_onboarding_discovers_deferred_tools_before_reporting_missing_inventory(self):
        _, body = self.frontmatter(MCP_SKILLS / 'onboarding' / 'SKILL.md')
        self.assertRegex(body, r'(?s)tool search.*`list_devices`.*discovery finds nothing.*unverified')

    def test_onboarding_limits_inventory_to_device_requests(self):
        _, body = self.frontmatter(MCP_SKILLS / 'onboarding' / 'SKILL.md')
        self.assertRegex(body, r'(?i)docs or how-to questions[^.]*directly[^.]*without device inventory')
        self.assertRegex(body, r'(?i)only when the request needs a device[^\n]*`list_devices`')

    def test_device_selection_and_workspace_are_explicit(self):
        body = self.read(MCP_SKILLS / 'onboarding/SKILL.md')
        for phrase in ('all pages of `list_devices`', 'user-named device',
                       'exactly one suitable ready device', 'several suitable ready devices',
                       'ask the user which', 'If connected through the Mobilerun plugin',
                       'uninstall and reinstall it to switch workspaces',
                       'do not guess the workspace name'):
            self.assertIn(phrase, body)
        self.assertNotIn('Pick the best ready device', body)
        account = self.read(MCP_SKILLS / 'account-and-billing/SKILL.md')
        self.assertIn('`onboarding`', account)
        self.assertNotIn('uninstall and reinstall', account)

    def test_terminal_results_and_precheckout_fares(self):
        main = self.read(MCP_SKILLS / 'mobile-tasks/SKILL.md')
        tasks = self.read(MCP_SKILLS / 'mobile-tasks/references/tasks.md')
        extraction = self.read(MCP_SKILLS / 'grounded-extraction/SKILL.md')
        for phrase in ('`get_task_summary`', 'requested result, device and task ID',
                       'without waiting to be asked', '`grounded-extraction`'):
            self.assertIn(phrase, main)
        for phrase in ('`outputSchema`', 'final answer', 'pre-checkout fare alone is not payment data',
                       'payment approval may be pending or card details may be visible alongside the fare',
                       'card numbers, CVV or saved-payment details', 'actual rule'):
            self.assertIn(phrase, tasks)
        self.assertRegex(tasks, r'(?i)card details may be visible alongside the fare, skip summaries and evidence')
        self.assertRegex(extraction, r'(?i)request[^.]*screenshots?[^.]*only if[^.]*payment handoff[^.]*permits[^.]*capture')
        self.assertRegex(extraction, r'(?i)fare[^.]*card details[^.]*skip[^.]*evidence')
        self.assertRegex(tasks, r'(?i)pass `outputSchema`[^.]*at dispatch')

    def test_docs_lookup_starts_with_public_docs_without_a_connector(self):
        _, body = self.frontmatter(MCP_SKILLS / 'mobilerun' / 'SKILL.md')
        section = re.search(r'(?ms)^## Look up Mobilerun docs\n(.*?)(?=^## |\Z)', body)
        self.assertIsNotNone(section, 'Missing the central docs lookup rule')
        self.assertRegex(section[1], r'start with the \[[^\]]+\]\(https://docs\.mobilerun\.ai\)')
        for path in MCP.rglob('*.md'):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotRegex(self.read(path),
                                    r'(?i)search_mobilerun|query_docs_filesystem_mobilerun|docs MCP')

    def test_phone_creation_approval_and_retry(self):
        _, body = self.frontmatter(MCP_SKILLS / 'account-and-billing' / 'SKILL.md')
        creation = body.split('## Phone creation\n', 1)[1].split('\n## ', 1)[0]
        for rule, pattern in (
            ('minute is proposed unless a subscription slot was requested', r'(?i)propose `minute` unless[^.]*subscription slot'),
            ('confirmation covers selected billing', r'(?i)confirm[^.]*selected billing'),
            ('minute consent uses the supported wording', r'Should I create it with minute billing\?'),
            ('confirm is required', r'`confirm: true`'),
            ('missing fields block creation', r'(?i)schema lacks either `billing` or `confirm`[^.]*stop'),
            ('no retry without both fields', r'(?i)do not[^.]*drop[^.]*retry'),
            ('no automatic billing switch', r'(?i)never switch billing automatically'),
            ('ambiguous result needs an inventory check', r'(?i)ambiguous[^.]*check `list_devices`[^.]*before retrying'),
        ):
            with self.subTest(rule=rule):
                self.assertRegex(creation, pattern)

    def test_mcp_listing_avoids_pricing_and_offers(self):
        commercial_wording = (r'(?i)\b(?:pric(?:e|es|ing)|trials?|discounts?|promotions?|'
                              r'credit balances?|included credits|phone credits|subscription offers?|'
                              r'subscription charges|minute rates?|free slots?|paid rentals?)\b')
        for path in [ROOT / 'README.md', *MCP.rglob('*.md')]:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotRegex(self.read(path), commercial_wording)

    def test_portable_connection_guidance(self):
        _, body = self.frontmatter(MCP_SKILLS / 'onboarding' / 'SKILL.md')
        for pattern in (
            r'`list_devices`.{0,200}empty list means \*\*connected',
            r'(?mi)^.*hosted OAuth.*browser.*$',
            r'(?mi)^.*local .*bridge.*credential.*$',
            r'(?mi)^.*do not.*browser sign-in.*bridge.*$',
            r'(?mi)^.*local-only installation check.*without live calls.*phone creation.*task execution.*$',
            r'(?i)keep an explicit iOS choice',
            r'`mobile-tasks`',
        ):
            self.assertRegex(body, pattern)
        remote = re.search(r'(?m)^- \*\*Remote bridge without client authentication:\*\* ([^\n]+(?:\n[ \t]+[^\n]+)*)', body)
        self.assertIsNotNone(remote, 'Missing remote bridge recovery guidance')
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
                            'Do not require sign-in or a client API key when the connection has no client authentication')
        self.assertNotRegex(body, r'/api/mcp/|localhost:|MOBILERUN_CLOUD_API_KEY')

    def test_reference_links_and_task_limits(self):
        bundle = MCP_SKILLS / 'mobile-tasks'
        reference_names = {'tasks.md', 'device-controls.md'}
        self.assertEqual({p.name for p in (bundle / 'references').glob('*.md')}, reference_names)
        for skill in SKILLS:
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
        self.assertRegex(main, r'(?mi)^.*check.*exposed.*optional write')
        self.assertIn('5 minutes or 10 calls', self.read(bundle / 'references/device-controls.md'))
        tasks = self.read(bundle / 'references/tasks.md')
        self.assertRegex(tasks, r'Check that `run_task` is exposed before')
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

    def test_copyable_task_goal_includes_payment_handoff(self):
        tasks = self.read(MCP_SKILLS / 'mobile-tasks/references/tasks.md')
        handoff = re.search(r'(?m)^> (Stop before .+)$', tasks)
        self.assertIsNotNone(handoff, 'Missing the payment handoff instruction')
        self.assertRegex(handoff[1], r'(?i)stop before[^.]*purchase[^.]*payment[^.]*subscription')
        self.assertRegex(handoff[1], r'(?i)never[^.]*capture[^.]*card data')
        self.assertRegex(handoff[1], r'(?i)no screenshots or UI state')
        self.assertRegex(handoff[1], r'(?i)saved-card approval is decided only by the user')
        example = tasks.split('## Example\n', 1)[1]
        goal = re.search(r'`run_task\(\{[^\n]*?task: "([^"]+)"', example)
        self.assertIsNotNone(goal, 'Missing the copyable task goal')
        self.assertIn(handoff[1], goal[1])

    def test_payment_handoff_requires_metadata_only_status_and_skips_risky_artifacts(self):
        tasks = self.read(MCP_SKILLS / 'mobile-tasks/references/tasks.md')
        handoff = tasks.split('## Payment handoff\n', 1)[1].split('## Example\n', 1)[0]
        self.assertRegex(handoff, r'`running`[^\n]*`pendingApproval\.kind`[^\n]*`payment_card`')
        self.assertRegex(handoff, r'(?i)if the status tool does not expose `pendingApproval`[^\n]*`running`[^\n]*may be waiting[^\n]*stop reading')
        self.assertNotIn('`paused`', handoff)
        self.assertIn('[Cloud Activity](https://cloud.mobilerun.ai/activity) → the task', handoff)
        self.assertRegex(handoff, r'expires after 5 minutes[^.]*`failed`')
        self.assertIn('If a task that could reach payment ends `failed`, ask the user before retrying.', handoff)
        self.assertRegex(handoff, r'(?i)card exposure is possible or unknown[^.]*skip[^.]*summaries[^.]*evidence')
        self.assertRegex(handoff, r'(?i)if metadata-only status is unavailable[^.]*report[^.]*limit')
        self.assertRegex(tasks, r'(?i)if the pause reason is not visible[^.]*viewer[^.]*do not fetch a summary')
        polling = re.search(r'(?m)^3\. (.*)$', tasks)[1]
        self.assertRegex(polling, r'could reach payment.*\[Payment handoff\].*Poll `get_task_status`')
        self.assertRegex(handoff, r'(?i)if metadata-only status is unavailable[^.]*do not read[^.]*status[^.]*summar')

    def test_identity_guidance_compares_existing_resources_to_personal_data(self):
        _, body = self.frontmatter(MCP_SKILLS / 'mobilerun' / 'SKILL.md')
        self.assertNotIn('offer Mobilerun first', body)
        self.assertNotIn('Payment handoff** below', body)
        self.assertRegex(body, r'existing Mobilerun resources before asking for personal data')

    def test_fleet_task_reads_defer_to_canonical_guidance(self):
        fleet = self.read(MCP_SKILLS / 'device-fleet/references/fleet-runbook.md')
        self.assertIn('Payment handoff', fleet)
        self.assertNotRegex(fleet, r'`(?:list_tasks|get_task_status|get_task_summary)\b')

    def test_catalog_lookup_does_not_require_the_installer(self):
        controls = self.read(MCP_SKILLS / 'mobile-tasks/references/device-controls.md')
        self.assertRegex(controls, r'(?i)for an install[^\n]*`manage_device_apps_install`')
        self.assertRegex(controls, r'(?i)availability[^\n]*missing app[^\n]*without the install tool')
