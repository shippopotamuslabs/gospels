# Who decides?

Dependencies point toward decisions. The domain takes facts as values. It never fetches time, randomness, permissions, storage, network or framework state. The application acquires facts and checks whether the operation may run. Adapters translate mechanisms. Only the composition root selects implementations.

An invariant holds regardless of who asked. A precondition governs this attempt. An incomplete setup can prevent a request reaching policy; it cannot redefine what valid data means. Test those decisions separately.

Give each invariant one owner. Aggregates enforce transitions; validated values reject impossible states at construction. Use pure services for decisions spanning aggregates or history. Normalize legitimate irregular input once at its owner, correcting producers in the same change. Neither persistence nor mapping repairs business rules. Read projections may be data-only; never persist them back as truth.

Separate persisted intent from runtime observations. Reconciliation compares them; a failed attempt does not silently rewrite the user's preference. Make ownership and lifetime of mutable state explicit.

Keep changes bounded. Name the current responsibility or genuine substitution behind a new abstraction. Don't add speculative compatibility layers or unrelated cleanup. Preserve behavior through independently verifiable slices. A stale example cannot overrule a contract.
