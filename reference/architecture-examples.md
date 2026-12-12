# Reconcile a bubble after boot

Instead of injecting a store and starting a service inside BootReceiver, map boot or replacement to an origin and invoke ReconcileBubbleUseCase. A tap supplies another origin. The application checks setup before passing enabled intent and observed state to ShouldAutoStartPolicy. A failed gate returns NotAllowed without touching BubbleServiceStarterPort. A denied start returns Refused. Bind AndroidBubbleServiceStarter where its service type is visible. Assert persisted intent survives denial.
