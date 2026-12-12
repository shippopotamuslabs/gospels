# Adopted Android telemetry profile

Keep these gates for existing adopters. New consumers choose their own endpoints and export policy.

Classification also decides the telemetry store. Each class has exactly one home, so
nothing is sent twice and no two series can disagree.

- **Exception records** (fatals, ANRs, handled exceptional failures recorded by the
  boundary) live in **Crashlytics**, the crash sensor: automatic capture,
  symbolication, grouping, breadcrumbs. Crashlytics data reaches Grafana through
  Crashlytics' native BigQuery export, queried via Grafana's BigQuery data source.
- **Outcome telemetry** (successes included; rates need denominators), traces,
  metrics, and operational facts live in the **OpenTelemetry stream** to Grafana.
- **The single designed exception** is a bare OTel counter marking that an
  exceptional failure occurred, for real-time rate alerting. The record itself stays
  in Crashlytics; the counter's rate alert is the real-time form of the
  exceptional-class alert, not a second page on the same condition.
- **A telemetry router per app** (infrastructure layer) owns the class-to-store
  mapping. It is the only code referencing either the Crashlytics SDK or the OTel
  exporter, gate-enforced. Its API is typed by telemetry kind with no destination
  parameter: callers declare what a fact is, the router decides where it goes.
  Layer-scoped facades give each outer layer only the emit methods legal for it
  (presentation emits outcomes, never exception records). Scrubbing, consent, and
  sampling are applied inside the router. Emission facades are app-shell and platform
  mechanisms owned by the boundary: not outbound ports, not use cases (this is the
  stated reconciliation with ARCHITECTURE-GOSPEL §3.4 and §3.5, not an override).
- **Correlation attributes** are shared across both stores: session, app version,
  hashed install id, trace id, stamped into Crashlytics custom keys and OTel
  attributes alike, so the two stores pivot into each other.
- **Alerting consolidates into Grafana.** Classification decides alert eligibility;
  volume decides paging. Expected failures never alert. Exceptional failures are
  recorded as errors and are alert-eligible; paging fires on actionable rates and
  burn, not on a single occurrence. Once an app's Grafana wiring is proven, all of
  its alerting consolidates into Grafana and its Crashlytics alert rules retire; the
  Crashlytics SDK remains the capture mechanism and stops being an alerting surface.
  During wiring, existing Crashlytics alerts stay live so coverage never gaps.
- **Export authentication is a per-app choice, made explicitly.** Where a repo's
  contract forbids embedding write tokens in the shipped artifact, export goes
  through an authenticated collector (the Firebase Auth / App Check callable shape).
  An existing embedded-key arrangement in one app is that app's gated legacy pattern,
  never a default another app inherits silently.
