# Avalonia desktop

Views own XAML, focus, gestures and window behavior. View models expose observable presentation values, validation, command availability and transient drafts, not controls or durable truth. Prefer typed compiled bindings with the correct data type per template. Keep converters pure. Call application operations for reads and writes; do not embed business decisions in code-behind or bindings.

Give each async command an explicit reentry policy. Reflect pending state in command availability, observe errors, and dispatch UI-bound changes on the UI thread. Cancel obsolete work and reject late results after replacement or close. Pair activation with subscription cleanup, account for reattachment and dispose owned resources at the end of their actual lifetime. The shell owns navigation, windows and dialog owners. Return typed dialog results and restore focus to the invoking control.

## Settings example

Load a preference through an application query. Bind the editable draft and validation messages to the view model. Save only a valid changed draft, disable duplicate submission and retain edits on rejection. Update the committed snapshot only on success. A closing window cancels outstanding work; a late completion must not change another window. Test these transitions without a window.

## Desktop interaction

Provide logical tab order, visible focus, accessible names and roles, keyboard equivalents for pointer actions, and contextual shortcuts that respect text editing. Support resize, high DPI, long labels and scaling without clipping. Don't make hover the only way to discover an action.

Map semantic brushes through theme dictionaries and dynamic resources. Use shared styles and control templates for type hierarchy, spacing, corner families and pressed states. Use desktop density and input conventions, not mobile dimensions. Test light and dark, high contrast and reduced motion. Provide opaque, legible fallbacks when translucency or animation is unavailable.

Use headless controls for binding, command, validation, theme and focus regressions. Verify platform dialogs, assistive technology, window management, compositor effects and monitor scaling on the supported desktop. Keep toolkit choices and launch commands local.
