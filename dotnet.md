# C# and .NET

Project references point inward. Keep business types and decisions independent of host, UI, persistence and transport assemblies. Application code checks eligibility and orchestrates effects through capabilities it owns. Adapters translate external data and exceptions. Register concrete implementations and lifetimes at the host boundary. An interface needs a real external seam or substitution, not one implementation per class by convention.

Enable nullable reference analysis. Model legitimate absence explicitly; validate external data at entry instead of suppressing warnings. Use immutable values and guarded constructors or factories. A record's `with` expression and default struct value must not bypass invariants. Expose snapshots rather than mutable collection aliases.

Return `Task` or `Task<T>` for asynchronous work. Pass `CancellationToken` to cooperating calls, distinguish caller cancellation from timeout, observe every task and avoid sync-over-async. Reserve `async void` for event boundaries that handle failures. The creator owns disposal unless ownership transfers explicitly. Use `using` or `await using` for owned resources; let the container dispose what it owns. Never capture scoped dependencies in singletons.

Represent expected rejection and partial success as typed outcomes with diagnostics. Preserve exception causes and stacks for unexpected faults. Propagate requested cancellation, never record it as a failure. Record once at the terminal host boundary.

Test pure decisions without a host. Inject controllable time and external seams; exercise cancellation, disposal and adapter translation deterministically. Check project references, nullable diagnostics, disposal and async misuse with build checks and Roslyn analyzers. Put formatting and diagnostic severity in `.editorconfig`; justify narrow suppressions. The consumer chooses SDK, packages, project names and commands.
