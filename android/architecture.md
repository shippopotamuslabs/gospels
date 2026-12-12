# Android boundaries

Enforce edges with Gradle and forbidden imports. Check same-module packages by architecture tests or review. Concrete module names, namespaces and bindings are local.

| Owner | Allowed responsibility and dependencies |
|---|---|
| Domain, pure JVM | Values, aggregates, services and pure `*Policy` decisions. No Android, framework, ports, publication or triggers. |
| Application, pure JVM | Domain plus application-owned `*Port` capabilities and `*UseCase` orchestration. No platform vocabulary, SDKs or framework types. |
| Infrastructure | Implement application ports. Map DTOs, persist, translate failures. No policy in SQL, mappers or storage. Persistence belongs here, not a sibling data layer. |
| Feature | Domain values for mapping only, application use cases and shared UI. No infrastructure or other feature imports. |
| Shell | Resources, manifest, navigation callbacks and DI composition only. No conditional policy disguised as a no-op binding. |

Each external capability has an application interface named for what it does. No `I` prefix, `Repository` interface or mechanism-specific name/signature. Domain-internal interfaces are services, not ports. Use `Android*`, `Room*` or `DataStore*` implementations; only concrete adapters may use `Repository`. Framework-only adapters live in infrastructure. An adapter naming an app-owned service or activity belongs in the app, bound there. Flattening a component name to a string requires a documented call-site exception.

## One request, one decision owner

Receivers, activities, accessibility and overlay services, tiles, providers and Workers translate an event to one application request, invoke one use case and report the outcome. Inject use cases, never ports or implementations. Only use cases call outbound ports. Load facts, gate setup, authorization, permissions, origin and running state, evaluate pure policy, perform authorized effects, return a sealed outcome. `NotAllowed` means not attempted; `Refused` means attempted and denied. Translate platform exceptions at the adapter.

Boot, package replacement and user actions supply origins to the same reconciliation use case. Show persisted intent in controls and observed actuals in status. Runtime singletons hold actuals only. Report and observe through use cases, acquiring the observation Flow once. No static listeners or singleton callbacks to update UI.

Application owns idempotency, retry eligibility and progress meaning through ports. Workers own request policy, backoff, progress API and byte-resume mechanics. Rethrow cancellation. Map transient IO, network and temporary quota failures to retry, permanent failures to terminal failure.

## Delivery

Extract embedded orchestration when touching an entrypoint if small and behavior-preserving. Otherwise file an issue naming component, orchestration and owning team and link `// DEBT:` at the site. Record exceptions separately. Plan Android issues around 400 production diff lines per PR, never cutting or counting tests. Split up front into green behavioral slices using flags, abstraction, expand/contract or unwired code. Justify truly atomic exceptions before starting, explaining why no intermediate state works.
