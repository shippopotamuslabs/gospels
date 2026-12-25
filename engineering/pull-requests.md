# Pull request descriptions

A description answers three questions for a reader who was not there: what changed, why, and how you know it works. Write for that reader, in that order.

**What changed:** two to five bullets, behavior in plain words. Never a file list; the diff shows files. Never restate the diff in prose.

**Why:** one to three lines and the ticket link. Reasoning longer than that lives in the ticket.

**Proof:** the tests, checks, and live verifications actually run, with their results. UI changes carry screenshots. A claim without a run behind it does not belong here.

**Notes** appear only when something is real: deletions named explicitly, migrations, follow-ups filed, or a place the diff would mislead. No empty sections.

The whole description scans in under a minute. The ticket reference and closing automation line go last.
