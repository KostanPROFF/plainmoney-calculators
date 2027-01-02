# App design reference

The app is a desk calculator: a dark green display holds the answer, the numbers you change sit under it, and everything else is a plain list. People open it for a minute to get one number, so the answer and the fields come first and explanations stay folded.

All values live at the top of `app.css`. Use the variables, not raw colors or sizes.

## Tokens

| Group | Variables | Use |
|---|---|---|
| Surfaces | `--page`, `--card`, `--well` | screen, grouped lists, tables inside a card |
| Text | `--ink`, `--soft`, `--prose` | main, secondary, long reading |
| Action | `--green` | links, buttons, selected tab, focus ring |
| Lines | `--rule`, `--edge` | separators (decorative), field borders (3:1 against what is around them) |
| Display | `--display`, `--display-ink`, `--display-soft`, `--chip`, `--warn`, `--bad` | the answer and its verdict |
| Type | `--t-note` .84, `--t-small` .9, `--t-body` 1, `--t-strong` 1.05, `--t-title` 1.2 rem | hints, secondary lines, labels, names, section titles |
| Shape | `--r-card` 16px, `--r-control` 11px | lists and display, fields and chips |
| Text size | `--text` | the iPhone's text size setting, 0.85 to 2, set by `PlainMoneyApp.swift` |

## Components

| Component | Behavior | VoiceOver |
|---|---|---|
| Display (`.display`) | stays on screen while the fields and the breakdown are, then scrolls away | read once, 0.9 s after typing stops (`role=status`) |
| Field (`.field`) | a tap selects the number; label on the left, above it at large text sizes | label, value, then unit, hint and error through `aria-describedby` |
| Row (`.row`) | whole row is the link, 52px or taller | name and description |
| Explanation (`.learn details`) | opens in place | heading inside the summary, so the rotor finds it |
| Reset and Clear | act at once, then turn into Undo | say that Undo is available |
| Wide table (`.table-scroll`) | scrolls inside its frame | a named region that takes focus |
| Title bar and tabs | keep their size at every text size, as iOS bars do; the tabs hide while the keyboard is open | |

## Before a release

- Every page at 320, 393, 820 and 1194 px, light and dark: nothing overflows, no script errors.
- Text size at the default, 135% and 200%: nothing is cut off.
- axe (WCAG 2.2 A and AA): no violations. Text 4.5:1, field borders 3:1, targets 44px (links inside sentences excepted).
- Keyboard: every control is reached in order and is never hidden behind the display or the tabs.
- On a real iPhone: VoiceOver through one calculator, keyboard open on the last field, numbers still there after a restart.
