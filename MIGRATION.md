# Moving to v2

Older pins are unchanged. After this major release fetch tags in each initialized submodule, check out the chosen tag detached, adopt the [consumer entry](README.md), update local links including section anchors, remove copied canon and commit the gitlink with local changes. Pointers retain paths, not section anchors or machine-readable contents. Check parsers before upgrading. Revert that consumer commit and update submodules to roll back. Retire pointers only after all supported consumers migrate, in a subsequent major release.

## Adoption evidence still needed

Only the standards checkout was available. Inventory Android (including Stratum), Rust and web pins, duplicated guidance, exceptions, visual baselines and gate output per consumer. Keep module names, vendored examples, SDK pins, tracker history, rollout status, provider bindings, export configuration and commands local. Verify Gradle/import checks, Detekt/Ktlint, Cargo/rustfmt/Clippy, ESLint/Stylelint or Roslyn as applicable, tests and telemetry ownership before retiring safeguards. Preserve [adopted telemetry controls](reference/observability.md). No pins or application checks change here.

Confirm selected icon (primary or accent), field input (bodyMedium or bodyLarge), chip corners (4 or 8dp), titleLarge weight (500 or 600), font asset spelling, on-accent text and light glass composites against approved visuals. Keep approved local choices until reviewed. Verify Stratum's permanent 4dp exception. The table remains authoritative until demonstrated duplication warrants DTCG-compatible data and selective generation; replace rather than duplicate the editable source.

## Section disposition and examples

- README installation and releases remain. Authority moves to the router. Instead of embedding Wumbo or opening an external guide, select voice for user copy. Keep its positive case, bans, examples, persona scope and three checks. Retire provenance and embedding instructions.
- Architecture 0–5: shared invariants plus Android edges, model ownership and naming. 6–9: local graph, Android placement, outcomes and reconciliation. 10: [boot example](reference/architecture-examples.md), setup moves from domain to application. 11: Android delivery and debt. 12–14: presentation. 15 and Rust 0–2: route to standalone Rust; replace Kotlin translation tables with concrete-first substitution rules.
- Style 1–7: Kotlin except Compose and presentation mechanics. 8 goes to tests, 9 to Workers, 10–11 to shared failures and adopted telemetry. The shell drains diagnostics instead of inner logging. Retire repeated boundary tables, copied formatting lessons and isolated rendering workarounds.
- Testing 1–5: behavioral evidence instead of school history and quotas. 6: local Jupiter and compatible UI runners, [optional recipes](reference/testing-recipes.md) instead of compulsory golden reads and destructive mutations. 7–8: retain useful sources, retire speculative stack mandates.
- Both palette lists merge by role. Inversion belongs in identity and colors. Archive ratified choices and [research](reference/design-rationale.md). Compose foundations, components, motion and button variants split between identity and Compose. Theme sketch yields to semantic roles. Glass dependencies stay local; foundation, styles, bars and overlays go to glass and [scroll example](reference/glass-examples.md). Permanent glazing with hairline replaces transparent-at-rest and borderless top instructions. Retire adoption chronology.

## Path map

| Legacy path | New owners |
|---|---|
| `ARCHITECTURE-GOSPEL.md` | [engineering/principles](engineering/principles.md), [android/architecture](android/architecture.md), [android/presentation](android/presentation.md), [engineering/failures](engineering/failures.md) |
| `RUST-ARCHITECTURE-GOSPEL.md` | [rust](rust.md), [engineering/principles](engineering/principles.md) |
| `CODE-STYLE-GOSPEL.md` | [kotlin](kotlin.md), [android/architecture](android/architecture.md), [android/presentation](android/presentation.md), [android/compose](android/compose.md), [engineering/failures](engineering/failures.md), [android/testing](android/testing.md) |
| `TESTING-GOSPEL.md` | [engineering/testing](engineering/testing.md), [android/testing](android/testing.md) |
| `COMPOSE-GOSPEL.md` | [design/identity](design/identity.md), [android/compose](android/compose.md), [android/glass](android/glass.md) |
| `BUTTON-SHAPE-GOSPEL.md` | [design/identity](design/identity.md), [android/compose](android/compose.md) |
| `GLASS-BARS-GOSPEL.md` | [android/glass](android/glass.md) |
| `WUMBO-GOSPEL.md` | [design/voice](design/voice.md) |
| `PALETTE.md` | [design/colors](design/colors.md) |
| `PALETTE-LIGHT.md` | [design/colors](design/colors.md) |

## Reading comparison

Run `python3 check.py` for current counts and exact paths. Old numbers estimate whole applicable documents including README at 3ebd4d0 (19,280 words), not observed sessions. New numbers count the router plus selected files once at migration, excluding local rules and references. Desktop additions alone: .NET 256 words, Avalonia 324. Add routes for other responsibilities touched.

| Scenario | Old estimate | New measured |
|---|---:|---:|
| Kotlin use case with failures | 12,338 | 1,824 |
| Compose button behavior and theme | 15,985 | 2,254 |
| Android copy | 1,385 | 775 |
| Rust native failure | 5,344 | 1,211 |
| Web landing page | 3,925 | 1,381 |
| Avalonia settings layout without copy | 2,543 (visual only) | 1,395 |
| Shared color role | 2,543 | 815 |
| Android test guidance only | 4,274 | 647 |
| Non-UI .NET library behavior | No prior profile | 881 |
