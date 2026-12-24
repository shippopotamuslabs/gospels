# Default to no comment

Default: none. A comment earns its place only by saying what the code cannot: a non-obvious reason, an external constraint, an invariant the types do not enforce, or a workaround and what removes it.

Never restate the code. Never narrate steps. Never keep commented-out code; delete it, git remembers. Change history and ticket narration live in the ticket and the PR, never in comments. A workaround comment names its ticket in one line. Track work in issues, not merged TODOs.

Doc comments cover public API only, state the contract rather than the implementation, and only where the signature does not already say it. One line is the norm. A comment longer than the code it annotates is a defect.

Rename before you comment. If a block needs a paragraph to be understood, extract it and name it instead.

Tests: the test name is the documentation. Comment only a fixture constraint the setup cannot show.
