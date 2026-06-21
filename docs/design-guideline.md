# NEC Codex — Design Guideline

A design system for the web interface over the NEC code lookup engine. Authored
with the **aesthetic** skill's four-stage framework: BEAUTIFUL · RIGHT ·
SATISFYING · PEAK.

## Concept

An electrician's reference should *feel* like the trade: precise, technical, a
little bit electric. The interface borrows the visual language of a circuit
board — a charcoal substrate, copper conductor accents, and arcs of electric
cyan — so the aesthetic reinforces the subject matter rather than decorating it.

## 1. BEAUTIFUL — Aesthetics

### Color palette
Dark, low-glare surface (electricians work in dim panels) with two functional
accents.

| Token         | Hex       | Role                                            |
| ------------- | --------- | ----------------------------------------------- |
| `--bg-0`      | `#0a0d13` | Page substrate                                  |
| `--bg-1`      | `#0f131c` | Console gradient base                           |
| `--surface`   | `#141a26` | Cards, raised panels                            |
| `--surface-2` | `#1a2233` | Chips, inset elements                           |
| `--line`      | `#232c40` | Borders / dividers                              |
| `--text-0`    | `#f3f6fc` | Primary text                                    |
| `--text-1`    | `#aeb9cf` | Body / secondary                                |
| `--text-2`    | `#6b7793` | Meta, captions, placeholders                    |
| `--copper`    | `#e09a4f` | **Primary accent** — copper conductor; actions  |
| `--arc`       | `#4fd6e6` | **Secondary accent** — electric arc; section IDs|

The copper→cyan gradient recurs in the headline, card spine, and relevance
meters to tie the system together. Accents are reserved for meaning (primary
action, article vs. section, relevance) — never used decoratively at large area.

### Typography
A three-voice technical pairing (Google Fonts), deliberately *not* Inter/Poppins:

- **Space Grotesk** (600–700) — display & card titles. Geometric, engineered feel.
- **IBM Plex Sans** (400–600) — body copy. Highly legible, neutral, technical.
- **IBM Plex Mono** (500–600) — code references, badges, meta. Monospace signals
  "this is a precise identifier" (article numbers, sections, scores).

Hierarchy: `clamp(2.6→4rem)` display → `1.22rem` card titles → `0.96rem` body →
`11.5–13px` mono meta. Tight negative tracking on display (`-0.03em`), open
positive tracking on mono labels (`0.04–0.18em`).

### Layout & white space
- Single 920px column — a focused reading measure, not a sprawling dashboard.
- Generous vertical rhythm (64px header pad, 38px to results, 14px between cards).
- A subtle masked grid + twin radial glows in the background imply a circuit
  board without competing with content.

## 2. RIGHT — Functionality & accessibility

- **Two search modes** (keyword / article №) via an accessible segmented toggle;
  placeholder and behavior adapt to the active mode.
- **Distinct states** for ready, loading (spinner), empty (mode-aware copy), and
  error (connection failure) — the user is never left guessing.
- **Contrast**: primary text `#f3f6fc` on `#0a0d13` (~17:1) and body `#aeb9cf`
  (~9:1) clear WCAG AA/AAA. Accent-on-dark badge text meets AA.
- **Focus visibility**: a 4px copper focus ring on the search field.
- **All output escaped** to prevent injection from reference data.
- **`prefers-reduced-motion`** disables animation/transitions wholesale.
- Responsive down to 360px (field and button stack; meter collapses gracefully).

## 3. SATISFYING — Micro-interactions

Timings follow the skill's 150–300ms guidance; entry uses ease-out, the field
glow eases out, and active states settle quickly.

| Interaction        | Effect                                  | Timing / easing          |
| ------------------ | --------------------------------------- | ------------------------ |
| Card reveal        | Rise + fade, 70ms stagger per card      | 500ms ease-out           |
| Relevance meter    | Width fills from 0 → score%             | 700ms ease-out           |
| Card hover         | −3px lift, spine widens 3→5px           | 250ms ease-out           |
| Button hover       | −1px lift, brightness + shadow bloom    | 180ms ease-out           |
| Field focus        | Copper border + soft 4px glow ring      | 220ms ease-out           |
| Eyebrow status dot | Expanding pulse ring                    | 2.4s loop                |
| Chip hover         | Cyan tint + −1px lift                    | 180ms ease-out           |

## 4. PEAK — Storytelling

The narrative is **"find the right code in a single spark."** The pulsing
status dot, the copper-to-arc gradient spine running down each result like a
live conductor, and the relevance meters charging up on reveal all sustain the
electrical metaphor. Restraint is the rule — one metaphor, applied
consistently, rather than a pile of effects.

## Engineering note

The frontend is a thin presentation shell. All ranking logic lives in
`nec_code_lookup.py` (`NECCodeLookup`); `app.py` exposes it at `/api/search` and
serves this single page. The Python engine remains the single source of truth.
