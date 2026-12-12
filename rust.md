# Rust

Put business decisions in a pure core crate. Pass clocks, randomness, paths and process facts as values. No filesystem, network, UI, storage or transport dependencies there. Outer functions acquire facts and perform effects. Enforce boundaries with Cargo edges and visibility. Compose concrete dependencies in `main`.

Use checked newtypes for validated facts, typestate for meaningful transition restrictions and exhaustive enums for closed alternatives. Express a decision as a function or method in its owning module, not a one-method wrapper. Keep stores concrete. A trait earns its existence: name the real or scheduled second implementation, test double or runtime plugin in review. Prefer concrete types and generic static dispatch; reserve dynamic dispatch for actual runtime selection.

Receivers convey what the caller can do next. Use consuming builders and `Drop` guards to express ownership. Revisit boundaries that force clones. Keep mutable shared state narrow, with locks local to the owner. Do not hold guards across unrelated work.

Keep Serde transport DTOs at the edge. State version and unknown-field policy explicitly. Convert with `From` or `TryFrom` and validate before entry. Return expected states as enums. Expose matchable error enums per library with `Result`, `From` and `?`; preserve sources. Only the application edge turns errors into human reports. If a model can act on an unreadable input, return actionable data while retaining the typed underlying failure for programmatic callers.

Check crate edges, visibility, must-use results, rustfmt and Clippy in the consumer. Test pure decisions directly and real adapters at their seams.
