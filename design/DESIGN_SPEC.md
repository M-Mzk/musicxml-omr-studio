# MusicXML OMR Studio — Design Specification v1.0 “Paper”

Status: proposal for the `docs/` demo rebuild. Deliverables: this spec,
`tokens.css` (drop-in CSS custom properties), `preview.html` (self-contained
mock of the key screens). Nothing under `docs/` was changed.

**One-line direction:** the interface is a quiet desk; the score is a sheet of
paper lying on it. Warm paper background, ink-navy text, one ultramarine
accent, engraved-serif display type, and Japanese typography treated as a
first-class citizen — not a fallback afterthought.

Why the current demo looks cheap (diagnosis, from `docs/style.css`): a
`prefers-color-scheme: dark` block auto-inverts the page into flat dark grays
with pure-black wells; the light theme itself uses system-ui at one size,
hard `#ccc` borders, saturated traffic-light colors (`#b00020`), and dense
1rem padding everywhere. None of that is a *design language* — it is browser
defaults with paint. This spec replaces it with tokens, a type system, and
component rules.

---

## 1. What the references do well — and what we take / refuse

| Reference | What it does well | We adopt | We deliberately do differently |
|---|---|---|---|
| **MuseScore Studio 4** (Muse Group; UX rebuild under Martin Keary) | The score stays black-on-white “like a printed page” while colour lives in the chrome around it: coloured cursor, selection colour, playback line. Brand analysis: “a notation brand lives in two places at once — the restrained sheet, and the interface colours that guide the eye.” | The two-world rule: **notation is never tinted**; colour belongs to UI chrome only. Selection = accent, playback/progress = accent. | MuseScore’s chrome is a dense professional toolbar wall. A *review* tool is not an *authoring* tool: we show one issue at a time with evidence, not 200 palettes. Whitespace is our feature set. |
| **StaffPad** (Apple Design Award) | Paper metaphor taken seriously: “pen and paper with digital powers”, adaptive toolsets that declutter (“the most common things you do are the most natural”), ambient background that changes with time of day, touch-to-move / pencil-to-draw role split. | Paper as the organising metaphor; **contextual tools** — the edit panel shows only operations valid for the selected note/issue; calm, unhurried visual tone. | No skeuomorphism, no ambient gimmicks. Our paper is flat, warm and still; the *content* (issues, evidence) supplies the life. |
| **Dorico** (Steinberg) | Modes (Setup/Write/Engrave/Print) separate tasks so each screen is uncluttered; arguably the cleanest engraved output and the most disciplined spacing of the desktop editors. | **Mode separation**: Review mode (triage issues) vs Edit mode (direct manipulation) vs Export — never all three shouting at once. Dorico-grade respect for spacing rhythm (our 8pt scale). | Dorico is still a desktop pro tool with pro density. We are a web review surface: one column of decisions, generous margins. |
| **Finale** (legacy) | Power and completeness; also a cautionary tale — decades of accumulated dialogs, inconsistent type, grey-on-grey chrome. | Nothing visual. | Everything visual: Finale is our anti-reference for “features first, design later”. If a control cannot justify its pixels, it does not ship. |
| **Soundslice** | Score locked to media; clicking a note jumps the video; the score is the interface, chrome recedes. Mobile-friendly, browser-native. | **The score is the interface**: issues are anchored *on* the staff (measure highlight, note ring), not only in a side list. Clicking an issue card scrolls/highlights the staff location and vice versa. | Soundslice optimises for practice/playback. We optimise for *adjudication*: every visual state must answer “what is wrong, where, based on what evidence”. |
| **Flat.io** | Clean, friendly web UI; beginner-safe; shortcut hints on hover; collaboration affordances. | Shortcut hints on hover (`kbd` chips), friendly empty states, web-native lightness. | Flat’s look is generic SaaS blue/white. Ours is paper/ink — category-distinct at a glance. |
| **Noteflight** | Document-like layout that feels familiar, like a word processor page. | The page-on-desk composition (centred sheet, margins as working space for annotations/evidence). | Noteflight’s chrome is dated and cluttered at the top. Our header is one 64px bar with three zones, nothing else. |
| **Linear** (modern product reference) | Restraint as craft: one accent, hairline borders instead of boxes, type doing the hierarchy work, tight tracking on display type, token discipline (published DESIGN.md with colour/type/spacing tokens). | Token discipline itself; hairlines over boxes; one accent reserved for primary action + focus; display type with slightly tight tracking. | Linear is dark-first near-black. We take its *discipline* and invert its *value*: a light paper system held to the same standard is rarer — and right for scores, which are read on paper. |
| **Apple HIG / Notion / Vercel** (general references) | HIG: clarity, deference, depth used sparingly. Notion: warm neutral grays, content-first, minimal chrome. Vercel/Geist: black-and-white precision, grid rigour. | HIG’s deference (UI defers to the score), Notion’s warmth in neutrals (our paper is warm, never clinical blue-grey), Geist’s grid rigour (8pt, aligned edges everywhere). | Consumer-minimal systems flatten domain character. We keep one domain flourish: an engraved serif (Fraunces) for display type — the typographic voice of printed music. |

Sources (accessed 2026-12-11):
- MuseScore 4.6 release notes — https://musescore.org/en/4.6
- MuseScore brand/interface analysis (score stays black-on-white, colour in chrome) — https://madegooddesigns.com/musescore-brand-guidelines/
- StaffPad design story (paper metaphor, adaptive toolsets, ambient background) — http://blog.confortitechnology.com/apple-dev-news/behind-the-design-staffpad/
- StaffPad (Apple Design Award) — https://www.cultofmac.com/news/staffpad-music-notation-ipad-app
- Soundslice / Flat.io / Noteflight comparisons — https://blog.tunescribers.com/2024/08/ and https://twostorymelody.com/best-music-transcription-websites/
- Linear design tokens & language — https://www.shadcn.io/design/adaptive and https://design-analyser.blueprintlab.io/docs/linear

### The bar: “better than published products” means, concretely
1. **No published OMR/review tool looks like paper.** They are either grey
   desktop chrome (Audiveris, Finale) or generic SaaS (Flat). A warm paper
   system with engraved display type is immediately, recognisably *ours*.
2. **Evidence is designed, not dumped.** Competitors show logs; we show a
   two-panel verdict card: source crop vs re-rendered notation, one decision.
3. **Japanese is designed, not localised.** Mincho display fallbacks, 1.65
   line-height for Japanese body text, and labels written for Japanese first
   (要確認 / 注意 / 速見） — most Western notation tools render Japanese as an
   afterthought in a fallback sans at cramped leading.

---

## 2. Foundations (all values live in `tokens.css`)

### 2.1 Colour
- **Desk** `--paper #F6F1E7` (warm off-white). **Cards** `--surface #FFFDF7`.
  **Score sheet** `--surface-pure #FFFFFF` — the only pure white on screen,
  so the eye always knows where the music is.
- **Ink** `--ink #1F2A44` (ink navy, ≈12.6:1 on paper), secondary
  `--ink-2 #4A556E` (≈6.9:1), captions `--ink-3 #79809A` (large/decorative
  only, never body text).
- **Accent** `--accent #2E4A8F` ultramarine ink — primary button, links,
  selection, focus. Used at most twice per screen. White on accent ≈7.4:1.
- **Priority** (desaturated, earthy — they must sit *inside* the palette,
  not shout over it): RED `--red #A4443C` terracotta, AMBER `--amber #9A6B1F`
  ochre, GREEN `--green #4A7A52` sage; each with `-ink` (text, ≥4.5:1 on its
  `-bg`) and `-bg` tint tokens. **Colour is never the only signal**: every
  priority use pairs colour + text label + left border or icon shape.
- **Dark mode: not in v1.** An auto-inverted dark theme is what cheapened
  v2. If dark ships later, it gets its own designed token set (“ink desk”),
  never a media-query inversion.
- **Full token values** (authoritative copy is `tokens.css`): paper `#F6F1E7`,
  paper-deep `#EFE7D7`, surface `#FFFDF7`, surface-pure `#FFFFFF`,
  ink `#1F2A44`, ink-2 `#4A556E`, ink-3 `#79809A`, line `#E2D9C6`,
  line-strong `#CBBFA3`, accent `#2E4A8F`, accent-hover `#243B73`,
  accent-soft `#E7EBF5`; RED `#A4443C` / ink `#8A332B` / bg `#F8ECE7`;
  AMBER `#9A6B1F` / ink `#75520F` / bg `#F6EEDA`;
  GREEN `#4A7A52` / ink `#38603F` / bg `#EAF0E6`.

### 2.2 Typography
- Display/headings: **Fraunces** (optical sizing, engraved feel), fallback
  `"Hiragino Mincho ProN", "Yu Mincho", "Noto Serif JP", serif` — Japanese
  headings set in Mincho, which is the correct register for printed music
  in Japanese.
- UI/body: **Inter**, fallback `"Hiragino Kaku Gothic ProN", "Yu Gothic",
  "Noto Sans JP", sans-serif`.
- Mono (evidence, hashes, MusicXML fragments): **IBM Plex Mono** / ui-monospace.
- Scale: 40 display / 28 / 22 / 18 / 16 body / 14 UI default / 12 labels.
  Body line-height **1.65** (Japanese needs it); headings 1.25. Section
  labels: 12px, uppercase-style with `letter-spacing: .08em` (Japanese labels
  use 字間 .08em without case change).
- Numerals for measures/counts: tabular (`font-variant-numeric: tabular-nums`).

### 2.3 Space, shape, elevation
- 8pt scale: 4/8/16/24/32/48/64/96 (`--space-1…8`). Page padding 32 desktop,
  16 mobile. Card padding 24. Issue-card internal rhythm 8/16.
- Radius: 6 inputs, 10 cards, 14 score sheet, pill badges/buttons-secondary.
- Shadows are *paper* shadows: soft, warm-tinted, low — `--shadow-card`,
  `--shadow-paper` (the sheet floats on the desk), `--shadow-pop` (menus).
  Borders are hairlines `--line #E2D9C6`; strong dividers `--line-strong`.

---

## 3. Components

### 3.1 Header (64px)
Left: wordmark — small staff-lines glyph (5-line SVG mark) + “MusicXML OMR
Studio” in Fraunces 18px. Centre: job context (score title · movement ·
engine + version, in `--ink-2`). Right: status pill (解析済み / 要確認 n件）
and one primary action （書き出し）. Hairline bottom border, `--surface`
background, sticky. Nothing else lives here.

### 3.2 Score panel — the sheet of paper
The staff container is a literal sheet: `--surface-pure`, radius 14,
`--shadow-paper`, padding 32/40, centred, max-width set by the system width.
Above it a quiet toolbar row (part selector, zoom, 原譜と並べる toggle) in
14px ghost controls. The *scan* and the *rendered staff* appear as two
sheets side by side (or stacked with a synchronised highlight) — never as a
picture-in-picture thumbnail. Issue locations are marked on the sheet:
measure tinted with the priority `-bg`, offending note ringed in the
priority colour + a numbered marker that matches the issue card.

### 3.3 Issue cards (the verdict card)
One card per issue, `--surface`, radius 10, `--shadow-card`, left border
4px in the priority colour. Anatomy, top to bottom:
1. Row: priority badge (pill, `-bg` fill, `-ink` text, label 要確認/注意/速見）
   + rule name in mono 12px (`measure_fill_gap`) + location
   (P1 · m.2 · staff 1 · voice 1) right-aligned in `--ink-2`.
2. Message in 14px body: what is wrong, in one sentence, numbers as
   fractions (3/4 vs 4/4), never floats.
3. Evidence strip: two mini-panels — 原譜 (source crop placeholder) and
   再描画 (re-render) — on `--paper-deep`, mono captions.
4. Decision row (APPROVAL items): primary 承認 / ghost 却下 / text-only 保留.
   MANUAL items show a single primary action （譜面で直す） that focuses the
   staff. AUTO box is a summary strip, not cards.
Keyboard: `j/k` move, `a` approve, `r` reject — hints shown as `kbd` chips.

### 3.4 Badges — the two axes, always separable
Priority badge = pill with priority colour (above). Repair-mode badge =
square-cornered (radius 6) neutral chip, `--paper-deep` fill, mono 11px
(`APPROVAL` / `MANUAL` / `AUTO` / `UNCLASSIFIED`). Different *shape language*
per axis so the axes can never be confused at a glance: round = how
carefully to look; square = how a fix may be made.

### 3.5 Buttons
- **Primary**: accent fill, white text, radius 8, padding 10/20, 14px 600.
  One per view region. Hover `--accent-hover`; focus `--focus-ring`.
- **Ghost**: transparent, 1px `--line-strong` border, ink text.
- **Text**: no border, accent text, underline on hover (destructive-ish
  actions like 却下 stay ghost, never red-filled — red is reserved for
  priority signalling, not actions).
- Disabled: 45% opacity, no shadow. All buttons ≥40px tall touch target.

### 3.6 Edit panel (direct manipulation)
Appears as a card docked right of the sheet (or below on mobile) only when
a note is selected — StaffPad’s adaptive-toolset lesson. Title: selected
note in Fraunces (A4 · 第3小節）. Controls are grouped ghost buttons
（音高を上げる/下げる， 音価， 休符に変換, タイ) with `kbd` hints; every edit
writes a log line immediately (see 3.7). No modal dialogs for note edits.

### 3.7 Log / 修正ログ
A quiet ledger, not a console: `--paper-deep` well, mono 12.5px lines,
timestamp + before → after (`A4 quarter → B♭4 quarter`), resolved issues
struck through in `--green-ink`. Max-height with scroll; newest at top.

### 3.8 Empty & status states
No issues: a centred Mincho line — 「問題は検出されませんでした」 — with the
quick-scan reminder (GREENも速見） underneath in `--ink-2`. Loading: the
sheet renders as a blank paper card with a single pulsing hairline; no
spinners on the paper.

---

## 4. Layout & responsive
- Max content width 1200px, centred, 32px gutters.
- ≥1024px: two-zone layout — sheet (flex 1) + right rail 360px (issues list
  scrolls independently; edit panel docks in the rail when active).
- 640–1023px: single column; rail becomes a section below the sheet; scan
  and staff stack with synchronised highlight preserved.
- <640px: padding 16, display type 32, issue cards full-width, decision
  buttons stretch to 48px tall, staff sheet padding 16 and horizontal
  scroll for wide systems (the paper scrolls, the desk does not).
- The desk (`body`) never scrolls horizontally; only the sheet may.

## 5. Accessibility (hard requirements)
- Contrast: body text ≥7:1 target (ink on paper 12.6:1); UI text ≥4.5:1;
  priority `-ink` on `-bg` ≥4.5:1; accent with white text 7.4:1.
- Priority never by colour alone: label + shape + position (see 3.3/3.4).
- Focus: `--focus-ring` (2px surface gap + 3px accent) on every interactive
  element, `:focus-visible` only; focus order follows reading order
  (header → sheet → selected issue → decisions).
- Targets ≥40px; keyboard map (`j/k/a/r`, `?` opens the shortcut list).
- `prefers-reduced-motion`: `--dur` becomes 0; selection/highlight changes
  are instant. Motion elsewhere is ≤160ms ease-out, transform/opacity only.
- Score images/scans always carry alt text naming part, measures, and the
  issue they evidence.

## 6. Implementation notes for the rebuild team
- Load `tokens.css` first; `docs/style.css` should consume variables only —
  no raw hex outside the token file.
- Delete the `prefers-color-scheme: dark` block from v2 entirely.
- Fonts: Google Fonts `Fraunces:opsz,wght@9..144,500;9..144,600` +
  `Inter:wght@400;500;600;700`; Japanese faces are system fonts
  (Hiragino/Yu) — do not webfont Japanese (file size, and system Mincho /
  Kaku Gothic are better tuned).
- `preview.html` in this folder is the visual contract: if a rebuilt screen
  disagrees with the preview, the preview wins until this spec is amended.
