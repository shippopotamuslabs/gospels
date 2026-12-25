# Read for the change

Use the consumer's pinned revision and applicable local contracts. Combine matching rows once, not whole directories. Add behavior and test rows for production behavior changes. Examples and migration notes are optional.

| Change | Read |
|---|---|
| Policy, ownership, dependencies | [Principles](engineering/principles.md) |
| Writing or editing code in any language | [Comments](engineering/comments.md) |
| Opening or updating a pull request | [Pull requests](engineering/pull-requests.md) |
| Outcomes, catches, retries, telemetry | [Failures](engineering/failures.md) |
| Behavior or tests | [Evidence](engineering/testing.md) |
| Kotlin code | [Kotlin](kotlin.md) |
| Rust code | [Rust](rust.md) |
| C# or .NET | [.NET](dotnet.md) |
| Desktop UI with Avalonia | [Avalonia](avalonia.md) |
| Android layers, ports, entrypoints | [Architecture](android/architecture.md) |
| Android state, screens, navigation | [Presentation](android/presentation.md) |
| Compose components | [Compose](android/compose.md) |
| Android bars, glass, insets | [Glass](android/glass.md) |
| Android behavior or tests | [Android testing](android/testing.md) |
| Visual design | [Identity](design/identity.md) |
| Color, theme, contrast | [Colors](design/colors.md) |
| User-facing words | [Voice](design/voice.md) |

Shared decisions govern. Platform rules specialize implementation. Local contracts supply product facts, commands and explicit exceptions naming rule, scope, reason and owner. Existing violations grant no permission. For a breach or unresolved conflict, stop, identify the file and rule, and request an explicit Contract Waiver before proceeding. For missing specialization, use applicable shared intent and local conventions, not invented rules.
