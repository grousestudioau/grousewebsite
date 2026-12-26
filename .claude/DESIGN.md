# Grouse Design System — Adventurer

*July 2026. Extracted from `grouse-homepage-v2.html`, which is the reference
implementation. The page is the source of truth; this doc describes it. If the
two disagree, the page wins and this doc is stale.*

Pairs with `Grouse — Adventurer Positioning One-Pager.md` (strategy, voice, the
filter). Supersedes the Bricolage/DM Sans system — kept at
`Grouse_Design_System_LEGACY-bricolage.md`.

Design discipline mirrors voice discipline: structural, calm, nothing decorative
for its own sake. The page is a field instrument, not a brochure.

---

## Colour

| Token | Value | Use |
|-------|-------|-----|
| `--navy` | `#2d3047` | Base. Dark sections, headings. |
| `--navy-deep` | `#232639` | Deeper navy, layering within dark sections. |
| `--orange` | `#ff6633` | Accent only — CTAs, emphasis. Never flooded. |
| `--paper` | `#f4f1ea` | Default page background. |
| `--paper-dark` | `#ebe7dc` | Alternating section background. |
| `--white` | `#ffffff` | Cards. |
| `--ink` | `#2d3047` | Body text. Same value as navy. |
| `--slate` | `#5b6b7f` | Secondary copy. |
| `--slate-light` | `#98a5b3` | Captions, meta. |
| `--hairline` | `rgba(45,48,71,0.14)` | Borders, dividers. Alpha, not solid. |

Navy is the base, orange is the accent, paper is breathing room. One orange only,
`#ff6633`, on light grounds too (Josh, 23 Dec 2026: no darker contrast orange for
text). It is 2.6:1 on paper, so keep orange text to headings, short emphasis and
links people know are links; body copy stays navy or slate. Orange draws the
eye to one thing; it never fills a page.

**Topographic texture** — the signature of the refresh. Contour lines, scoped per
section, always decorative and `pointer-events: none`:

| Token | On paper | On navy |
|-------|----------|---------|
| `--topo-c` (contour) | `rgba(45,48,71,0.085)` | `rgba(244,241,234,0.07)` |
| `--topo-idx` (index line) | `rgba(45,48,71,0.16)` | `rgba(244,241,234,0.13)` |

Topo images sit at `opacity: .85–.9`, ~560–620px, bled off the section edge
(`right: -140px` / `left: -140px`), `z-index` below content. Grain overlay is a
separate `.grain` layer.

## Type

Three families, three jobs.

- **Display — `geom-graphic`** (Adobe Fonts), weights 600/700. `h1, h2, h3` and
  `.signplate` only.
- **Body: `GrouseText`** (the app's font, since 23 Dec 2026), 400 and 500, with 500
  used for bold, self-hosted in `_includes/fonts.html`. Barlow is the fallback.
- **Labels — `Rajdhani`** (the app's label face), SemiBold for 400 to 600
  and Bold for 700, self-hosted in `_includes/fonts.html` with
  `size-adjust: 108%` so it keeps the cap height of the Space Mono it
  replaced (Dec 2026). Class `.mono`: uppercase, tracked. For labels of
  one to three words; a sentence is never in capitals. Its figures differ in width, so not for numbers
  read down a column.

`geom-graphic` is a Typekit/Adobe Fonts webfont — it needs a reachable kit link.
Anything that has to render offline or get exported (PDF, email, ad creative)
must have a fallback decided, not inherited.

**Scale**

| Role | Value |
|------|-------|
| Hero H1 | `clamp(44px, 8.4vw, 122px)`, `line-height: 1.05`, uppercase, `ls .01em` |
| Display large | `clamp(38px, 6.6vw, 96px)` |
| Display medium | `clamp(34px, 5.4vw, 64px)` |
| Section heading | `--h-section: clamp(31px, 4.2vw, 48px)` |
| Body | 16.5–19px, `line-height: 1.65` |
| Secondary | 15px |
| Labels / meta | 11–12px, `letter-spacing: .08em` |

Body floor is **16.5px**. Labels at 11–12px are the one exception: they read as
instrument labels, not sentences, and only survive at that size in uppercase
Rajdhani with tracking. Do not set prose below 15px.

## Radius

`3px` (default) · `4px` (cards, panels) · `50%` (circular) ·
`3px 4px 3px 5px` (irregular — hand-drawn field-notes edge, used deliberately).

> **This reverses the legacy system**, which mandated 8/12/16 and explicitly
> banned "3–6px near-hard corners." The adventurer look is hard-edged and
> surveyed on purpose. Flagging it as a decision, not drift — if it *was* drift,
> this is where to catch it.

## Layout

- **Container:** 1100px max, the header and footer included (1280px for
  full-bleed/topo sections).
- **Side padding:** 40px, 24px on a phone.
- **Reading column:** 560px. Short measures — 420px for callouts.
- **Hero padding:** `14vh 26px`.
- **Alignment:** left by default. Centred only where it earns it.

## Motion

The system the legacy doc never had. Already implemented in v2 — extend it, don't
reinvent it.

| Token / pattern | Value |
|-----------------|-------|
| `--ease-out` | `cubic-bezier(0.22, 1, 0.36, 1)` |
| Spring (playful, rare) | `cubic-bezier(0.34, 1.56, 0.64, 1)` @ `.45s` |
| Scroll reveal | `.reveal` → `opacity: 0; translateY(26px)` → `.in`, `.9s` |
| Hover / interactive | `transform` + `box-shadow`, `.25s`–`.35s` |
| Ambient loops | `spin 50s`, `march 2.2s`, `th-march 1.4s` — linear, infinite |

`.reveal` is driven by `IntersectionObserver`, which adds `.in`. Reveals are
slow (`.9s`) and short (26px) — the page settles, it doesn't perform.

**Reduced motion is handled and must stay handled:**

```css
@media (prefers-reduced-motion: reduce) {
  .grain { display: none; }
  .reveal { opacity: 1; transform: none; transition: none; }
  #loop-path, #loop .needle, .trailhead .th-line { animation: none; }
  .hero .video { display: none; }
}
```

Any new animation gets an entry here. No exceptions.

**No animation library.** The page is static HTML with inline CSS/JS and no build
step. Reveals, hovers, and loops are covered by CSS + `IntersectionObserver`
above. For scroll-linked effects use `animation-timeline: view()`; for layout
morphs use `element.animate()`. Reach for a dependency only if a real effect
proves impossible natively — not before.

## Components

- **Buttons:** orange fill, white text, 3px radius. A section has one filled button,
  for what most people should press; the rest are outlined, the same size. Two equal
  choices (two coaches, two prices) look the same unless the words recommend one. The
  header's booking button is an outline while the page's own button is on the first
  screen, and fills once you scroll past it.
- **Cards:** white, 4px radius, `--hairline` border. No orange tab: that belongs to the
  pinned notes on the home page's trail. A card that goes somewhere is one link
  (`.card-link` in `assets/css/grouse.css`): the heading holds the link, an orange
  arrow marks it, and there's no Read more line.
- **Dark sections:** navy / navy-deep for emphasis moments (hero, closing CTA).
- **Signplate:** navy bg, paper text, geom-graphic 600 — the wayfinding marker.
- **Eyebrows and signplates:** Rajdhani, uppercase, tracked. Rare, as in the app:
  only where it adds something the heading under it doesn't say (Josh, 23 Dec
  2026: a plate that repeats its title is a problem). The home page's trail
  plates are the exception. On the other pages only Memberships and Philosophy have
  one, because it's the page's name and the heading doesn't say it.
- **Lists:** rows divided by hairlines, no ring or dot bullets (Josh, 23 Dec 2026:
  "lame and generic"). Steps in order get 1, 2, 3, with no leading zero, and only where
  the order needs saying (First session). Reasons and points get no numbers.
- **Questions:** each question a white card with a hairline edge that opens to its
  answer (`details.faq-card`, styles in `assets/css/grouse.css`).
- **Photo rows:** `.gal`, with `_includes/photo-rows.html`. You swipe on a phone; a mouse
  or the keyboard gets two arrows that grey out at the ends. The next photo shows at the
  edge. See the gym and Grouse Games use it.
- **How a page ends:** a heading and one button. No sentence repeats the offer, because
  the button says 50% off.
- **Orange words in a heading** stay on one line, and the heading shrinks to fit down to
  320px. A hero hides what runs off its edge, so a check for sideways scrolling misses it.
- **One word for one thing:** schedule, not timetable. Blog, not Journal.
