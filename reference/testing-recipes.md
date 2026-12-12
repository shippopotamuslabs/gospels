# Optional Android recipes

#### 6.3.1 ViewModel testing (JUnit 5 + Turbine + Fakes)

Construct the ViewModel directly with fakes (or use cases backed by
fakes), register the Main dispatcher extension, and assert on the
`uiState` flow with Turbine: collect the initial state, invoke the
user action, then `awaitItem()` through the loading state to the final
state and assert on its content. State in, action, state out. No
`verify`, no interaction counting.

#### 6.3.2 Fakes over mocks

A mock programs expectations about how the code under test calls its
collaborators, so it breaks when the internal call pattern changes
even though behavior did not. A fake is a small real implementation:
an in-memory `MutableStateFlow` behind the port interface, plus
seed/failure toggles for the test to steer. Tests written against
fakes survive refactors that keep behavior; tests written against
mocks break on both.

#### 6.3.3 Awaiting fire-and-forget persistence (`runTest` + `Dispatchers.IO`)

An infrastructure adapter that updates an in-memory cache synchronously but
persists asynchronously — `scope.launch(Dispatchers.IO) { … }` —
**cannot** be awaited with a virtual-time poll inside `runTest`.

**Why it flakes:** `delay(N)` inside `runTest` advances *virtual*
time, not wall-clock time, so it completes in ~0 ms regardless of `N`.
The real `Dispatchers.IO` coroutine racing it may not have run yet, so
the assertion fires against stale state. Increasing `N` does not help.

Two correct shapes:

- **Option A (preferred): inject a `TestDispatcher` for the IO path.**
  Make the persistence dispatcher a constructor parameter, pass a
  `TestDispatcher` in tests, then `advanceUntilIdle()` —
  deterministic, no real threads.
- **Option B: `join()` the background Jobs.** When the class owns a
  real `CoroutineScope`, join its child coroutines before asserting,
  and assert both the cache and the persisted store.

Follow whichever option matches the class's construction; never bridge
real-dispatcher work with a `delay()` poll.

## Further reading

- [Android testing strategy pyramid](https://developer.android.com/training/testing/fundamentals/strategies) — many-small / few-big qualitative pyramid, 5-layer option, no numeric ratio.
- [Android testing fundamentals](https://developer.android.com/training/testing/fundamentals) — small / medium / big sizes; local vs instrumented as the primary distinction, orthogonal to size.
- [Robolectric on Android developers](https://developer.android.com/training/testing/local-tests/robolectric) — JVM simulator for unit and UI tests; not a device replacement; prefer refactoring without shadows.
- [Android test doubles](https://developer.android.com/training/testing/fundamentals/test-doubles) — fake/mock/stub/dummy/spy/shadow definitions; fakes preferred over stubs; fakes or mocks preferred over spies; hermetic tests and DI.
- [What to test on Android](https://developer.android.com/training/testing/fundamentals/what-to-test) — persistence and network doubles; activities/fragments hold no business logic.
- [Just Say No to More End-to-End Tests (Google Testing Blog, 2015)](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html) — origin of the 70 / 20 / 10 first-guess split.
- [Fowler: Test Double](https://martinfowler.com/bliki/TestDouble.html) — dummy / stub / fake / spy / mock taxonomy.
- [Fowler: Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) — classical vs mockist; real objects where possible; mocks for collaborators with interesting behavior.
- [Fowler: Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html) — many low-level tests over few broad-stack GUI tests.
- [TotT: Fake Your Way to Better Tests](https://testing.googleblog.com/2013/06/testing-on-toilet-fake-your-way-to.html) — a fake is a lightweight implementation unsuitable for production.
- [TotT: Don't Overuse Mocks](https://testing.googleblog.com/2013/05/testing-on-toilet-dont-overuse-mocks.html) — prefer hermetic servers and fakes over mocks where possible.
- [TotT: Don't Mock Types You Don't Own](https://testing.googleblog.com/2020/07/testing-on-toilet-dont-mock-types-you.html) — Google's advice to wrap unowned types behind an owned seam (this gospel fakes that owned seam per s4.1 rather than mocking it).
- [TotT: Know Your Test Doubles](https://testing.googleblog.com/2013/07/testing-on-toilet-know-your-test-doubles.html) — double definitions; prefer real or fake execution over verifying state-changing calls.
- [Software Engineering at Google, Ch. 13: Test Doubles](https://abseil.io/resources/swe-book/html/ch13.html) — real implementation first, fake second; avoid interaction testing where possible; mocks legitimate for hard-to-trigger paths.
- [London vs Detroit school naming](https://www.tricentis.com/learn/test-driven-development) — mockist/London vs classicist/Detroit-Chicago mapping; lineages tied to Freeman & Pryce and Beck.
- [Testing Library guiding principles](https://testing-library.com/docs/guiding-principles) — tests resembling software use; DOM nodes over instances.
- [Vitest mocking guide](https://vitest.dev/guide/mocking) — `vi.mock` mechanics, hoisting, automock strategies.
- [Vitest module mocking](https://vitest.dev/guide/mocking/modules) — factory / no-factory / `__mocks__` strategies.
- [Jest manual mocks](https://jestjs.io/docs/manual-mocks) — user-module vs Node-module mocking.
- [Vitest request mocking (MSW recommendation)](https://vitest.dev/guide/mocking/requests) — mock network via Mock Service Worker, not module patches.
- [MSW best practices](https://mswjs.io/guides/best-practices/) — network-boundary fakes; describe the network you want.
- [Playwright best practices](https://playwright.dev/docs/best-practices) — user-visible behavior; isolated tests; don't test third-party dependencies.
- [Playwright network mocking](https://playwright.dev/docs/mock) — route interception and fulfillment at the transport edge.
- [Go httptest package](https://pkg.go.dev/net/http/httptest) — loopback servers and response recorders from stdlib.
- [Go testing talk (2014)](https://go.dev/talks/2014/testing.slide) — testing HTTP clients and servers with `httptest`.
- [Go tutorial: add a test](https://go.dev/doc/tutorial/add-a-test) — table-driven test idiom.
- [pytest monkeypatch](https://docs.pytest.org/en/stable/how-to/monkeypatch.html) — seam patching with automatic undo.
- [pytest fixtures explained](https://docs.pytest.org/en/stable/explanation/fixtures.html) — fixtures as named setup/teardown and DI.
- [pytest fixtures how-to](https://docs.pytest.org/en/stable/how-to/fixtures.html) — fixture mechanics.
