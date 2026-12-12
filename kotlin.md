# Kotlin

Use Kotlin 2.x/K2. Declare public function return and property types. Prefer `val` and immutable collections. No `!!`: handle absence or use `requireNotNull` with a meaningful message for a real precondition. Use `when` for three or more branches and named arguments for three or more parameters or ambiguous calls. Group repeated extensions by purpose.

Use lowercase packages, PascalCase types and composable nouns, camelCase properties and verb-first functions, UPPER_SNAKE_CASE constants, snake_case resources and `_uiState` style private backing flows. KDoc public classes and non-obvious public functions. Explain why, not syntax. File comments are for contracts or architecture. Track work in issues, not merged TODOs.

Use structured scopes, propagate cancellation even through result wrappers, and never use `GlobalScope` or production `runBlocking`. Model expected alternatives with sealed outcomes, contextual partial diagnostics with sealed feature types, and genuinely fallible calls with `Result` or an explicit equivalent. Protect invariants with `init` checks or factories and named transitions, not unchecked `copy` on aggregates.

Keep formatter rules until automated locally: four spaces, 120 columns, multiline trailing commas where legal, one blank line between functions, imports in Kotlin, Android/Compose, third-party, project order. Verify Ktlint and Detekt configuration rather than assuming defaults.
