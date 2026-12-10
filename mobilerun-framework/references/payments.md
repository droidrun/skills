# Payments and cleanup

Purchasing numbers, mailboxes or proxies may require payment. Obtain explicit approval. A `PaymentRequired` exception can carry checkout details and a resource ID. Treat checkout URLs as sensitive. `await error.wait_until_paid(timeout=600)` resumes the existing pending purchase rather than creating another. A non-interactive pending number or mailbox remains intact on timeout; callback and interactive checkout modes can cancel on timeout or interruption. Check the relevant resource README and reconcile state before retrying an ambiguous purchase.

Track ownership: close resources this run created, subject to `keep=True`; never release resources handed in by ID. Closing a phone does not cancel a separately purchased proxy. API key scope governs access, not a client-side charge ceiling.
