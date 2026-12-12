# Classify at the owner, record at the handler

Classify each new failure in the same change. Presentation owns malformed input, domain owns broken business rules, application owns eligibility and infrastructure translates mechanism failures with the cause intact.

| Case | Surface | Record |
|---|---|---|
| Normal answer, including ordinary absence | Value or explicit state | Outcome, including successes for denominators |
| Expected rejection | Typed reason, actionable copy; distinguish not attempted from attempted and denied | Outcome only, never page |
| Partial success | Useful value plus contextual, feature-owned typed diagnostics | Outer feature handler drains once; expose meaningful degradation as state |
| Exceptional failure | Stop unsafe work; boundary returns safe generic result with correlation | One detailed record, alert on actionable rate or burn |
| Caller cancellation | Propagate unchanged, release resources | No failure event or retry |

Prefer an explicit result for fallible operations. Use a named idiomatic alternative when the surface requires it, not routine throw/catch branching. Catch only specific failures you can recover from, translate with cause, or handle terminally. Otherwise propagate. Cancellation rethrow is separate. No empty catches, silent defaults, log-and-rethrow or logging an error returned to a caller. Handling changes the result type. Verify exact diagnostics, including context and order where meaningful.

Domain and application have zero logging imports, calls, ports or injected loggers. Adapters may report independent operational facts, never the error they pass on. Name one exceptional handler per boundary in the outer shell. Presentation may emit outcomes, not exception records. A typed infrastructure router alone touches SDKs; restrict facades by layer. Apply consent, scrubbing, sampling and correlation there. One home per record, no duplicate alerts. Retain adopted export and alert safeguards during migration.

Verify module and import restrictions, search inner sources for logging, inspect catches and terminal returns, enforce must-use results where supported and show adopting gates running. Fix touched violations now when small; otherwise track component, owner and problem in an issue and link `// DEBT:` at the site.
