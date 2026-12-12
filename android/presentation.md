# Screen ownership

The shell owns `NavHost`. Routes obtain the ViewModel, collect with `collectAsStateWithLifecycle()` and hoist navigation callbacks. Each screen owns its ViewModel, Scaffold, inner padding and TopAppBar. No root Scaffold, DynamicTopBar, threading padding down the tree or passing NavController into composables.

Expose one `StateFlow<UiState>` per ViewModel. Derive it with `stateIn` and `WhileSubscribed(5_000)` rather than mirroring collections manually. Use atomic `update` and immutable data-class `copy` for local draft and presentation state. Use immutable collections from `kotlinx.collections.immutable`. No mutable flows exposed, Android types in state, or domain types embedded in state, events, drafts or composables. Map at the ViewModel boundary with pure mappers taking values, never use cases.

Read and write durable facts only through use cases. Combine multiple sources in one application read model, never in the ViewModel. Launch actions in `viewModelScope`. Deliver one-shot events via `Channel<Event>(Channel.BUFFERED)` and `receiveAsFlow()`, collected in screen `LaunchedEffect(Unit)`, not SharedFlow.

Provide accessible descriptions and semantic roles, scalable sp and a TalkBack path without shortcuts. Each composable file includes light and dark, empty, populated/long and loading previews using fake UI models only, never Hilt or real ViewModels.
