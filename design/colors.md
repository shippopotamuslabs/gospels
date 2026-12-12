# Semantic colors

This table wins over mockups. Preserve distinct roles even when values coincide. Map canvas, subtle chrome, raised surfaces 1–3, decorative borders, text hierarchy, action states and status colors by name. Eight-digit colors are RRGGBBAA; move the final byte first for AARRGGBB. Preserve fractional alpha until output. Do not invert or derive modes automatically.

Use text-primary on bg-base (dark 16.63:1). Normal text needs 4.5:1, meaningful controls, focus and large text 3:1 against adjacent colors. Check final composites including hover, active and glass. Faint is disabled or incidental only; use readable tertiary or stronger for meaningful hints. Decorative borders and translucent rings alone cannot identify controls. Use solid accent-base for focus on canvas; verify against both neighbors. Light border-strong is the interactive boundary on canvas.

On accent-base use dark-mode bg-base or light-mode surface-1 as foreground, subject to visual review. White on dark accent fails (3.41:1). Recheck pressed fills separately. On accent-muted-bg over canvas use dark text-primary or light accent-deep. Light warning-amber works on white, not canvas (4.23:1); use primary text plus an icon there. Check status with a non-color cue. Retune translucent effects independently by mode.

| Role | Dark | Light |
|---|---|---|
| bg-base | #0D0E11 | #F4F4F8 |
| bg-subtle | #111216 | #ECECF1 |
| surface-1 | #181A20 | #FFFFFF |
| surface-2 | #1F222A | #EFEFF4 |
| surface-3 | #272A33 | #FFFFFF |
| border-default | #2A2E39 | #C6C7D1 |
| border-strong | #343A48 | #83858F |
| border-subtle | #20222E | #E2E2EA |
| text-primary | #EDEEF0 | #1B1C22 |
| text-high | #C5C7DD | #2C2E3E |
| text-secondary | #A1A5B0 | #494B5C |
| text-tertiary | #858994 | #63667A |
| text-faint | #6E7280 | #83868F |
| accent-base | #7A7CFF | #5457E8 |
| accent-hover | #8D8FFF | #4849D6 |
| accent-active | #5F62B9 | #3739B8 |
| accent-border-subtle | #4B4EBF | #7A7CFF |
| accent-deep | #3B3BAA | #2F31A0 |
| accent-muted-bg | rgba(122,124,255,0.15) | rgba(84,87,232,0.12) |
| focus-ring | rgba(122,124,255,0.40) | rgba(84,87,232,0.60) |
| success-muted-green | #7DBE8C | #2E7D43 |
| warning-amber | #D9B07A | #9C6B10 |
| danger-soft-red | #E07A7A | #C02E3A |
| info-sky-blue | #7BB5D6 | #1F6FB4 |
| bg-scrim | rgba(13,14,17,0.80) | rgba(13,14,17,0.45) |
| surface-overlay | #1F222AF2 | #FFFFFFF2 |
