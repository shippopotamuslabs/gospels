# Compose components

Use Material 3 Expressive. One public composable per file, private helpers and previews below. Layout emitters take `modifier: Modifier = Modifier` last and apply it outermost. Respect modifier order. Prefer slots over giant parameter lists, explicit data over CompositionLocal except cross-cutting configuration. Control inputs with value and callback. Keep focus, dropdown and animation local. Hoist business state. Prefer stable method references, stable lazy keys for every item and no fresh callbacks per item. Use `derivedStateOf` for derived state, not heavy work during composition. Pass high-frequency reads as leaf lambdas and defer offsets and drawing. Only annotate guaranteed stability after profiling.

Use spacing tokens 4/8/12/16/24/32/48/64dp. Major grid 8, micro 4, stacked action gap 8, margins 16 mobile/24 tablet, centered tablet content max 600. Shape steps 4/8/12/16/28/full. Subtract inset from outer radius, floor at zero. Expressive morphs may use Cookie4Sided, Clover, Squircle or Arch. Dark elevation 0/1/3/6dp maps to base and surfaces 1–3 with accent tint 0/5/8/11%, no shadow.

## Type and buttons

Use theme type, Roboto Flex or Google Sans Flex fallback. Size/line in sp, large to small: display 57/64 (hero only, tracking −0.25), 45/52, 36/44; headline 32/40, 28/36, 24/32; title 22/28, 16/24, 14/20; label 14/20, 12/16, 11/16; body 16/24, 14/20, 12/16 (tracking +0.15). Default 400, labels and titles 500, emphasis 600. For disputed field style, chip corners, titleLarge weight and font asset use the approved consumer theme; absent one, request design review.

Use `Shippopotamus` prefix. `ShippopotamusButtonShape` is CircleShape, square variant 12dp or 16dp large, 8dp inside a 12dp card with 4dp inset. Both press to `ShippopotamusPressedShape` 12dp, high stiffness spring, scale 0.96 and ripple. Height 40dp or 56 CTA, labelLarge, horizontal padding 24 text-only, 16 with leading icon (18, gap 8), 12 Text. Filled accent, Tonal muted, Elevated, Outlined 1dp default, Text in descending emphasis. Use accessible foreground pairs. Icon and segmented/toggle controls 40, icon 24, selected tonal. Navigation rail 80, bar 3–5 destinations. Bar effects belong to glass.

## Component defaults

- FAB: small 40 / medium 56 / large 96; shape large 16dp or full (extended); accent container, icon 24dp. Extended FAB 56dp height, labelLarge, 16dp icon gap.
- TEXT FIELDS: height 56dp; padding 8dp vertical, 16dp horizontal (12dp with icons); icon-to-text gap 16dp; supporting-text top gap 4dp. Filled: surface-2 container, extraSmall top-only radius, active indicator 2dp accent / inactive 1dp. Outlined: transparent, 1dp border-default (2dp accent focused), extraSmall all corners, label padding 4dp. Float bodySmall to labelSmall, supporting bodySmall, text-secondary labels.
- CARDS: Elevated = surface-1 + 1dp tonal; Filled = surface-2 flat; Outlined = transparent + 1dp border. Shape medium 12dp (large 16dp hero), padding 16dp, click = ripple + elevate to 3dp.
- CHIPS: all 32dp height, label labelLarge, horizontal padding 16dp, icon gap 8dp. Assist: small 8dp, 1dp outline. Filter: small, check 18dp, selected = tonal. Input: avatar 24dp + close 18dp. Suggestion: tonal.
- SWITCH: track 32dp high × 52dp wide, full pill; thumb 24dp; inactive track border-default color; active track accent; thumb white; touch auto-48dp.
- CHECKBOX/RADIO: 20dp visible, 48dp touch; checkbox small 4dp, radio full; active accent.
- SLIDER: track 4dp, active accent, inactive border-default, thumb 20dp, halo 40dp press, 48dp touch height.
- BOTTOM SHEET: extraLarge 28dp top-only, surface-3 container at 6dp/11% tint, drag handle 32×4 #6E7280, scrim palette scrim. DIALOG: extraLarge 28dp, surface-3, padding 24dp, button gap 8dp, title titleLarge.
- LIST ITEM: one-line 56dp / two-line 72dp / three-line 88dp; leading icon 24dp, padding 16dp, gap 16dp; title titleMedium, subtitle bodyMedium text-secondary.

## Accessibility & motion (non-negotiable)
- 48×48dp minimum for EVERY interactive (minimumInteractiveComponentSize). Radio/checkbox hit areas expand to 48dp.
- Motion: MotionScheme.expressive() spring physics default; emphasized easing for hero, standard for containers, 300–500ms. Shape morphing is a first-class interaction primitive.
- Haptics: light click on toggles/switches, medium on FAB press (HapticFeedback).
