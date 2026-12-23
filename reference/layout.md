# The layout field guide

Give related things less space than unrelated things. When the window shrinks, keep the task in view, even if its controls have to move.

## Start with the task

Identify the main action, the content it acts on and the context needed to finish. Sketch the narrowest useful arrangement first. Add a pane only when seeing both parts at once saves work.

| User intent | Start narrow | Spend extra width on |
|---|---|---|
| Read a guide | One text column with a contents link | A persistent index and quiet margins |
| Browse peers | One item per row | More columns, with a minimum useful item width |
| Inspect records | List → record → Back | Selected row beside the record |
| Edit with context | Editor above comments or a sheet | A supporting pane beside the editor |
| Confirm a brief action | Temporary surface with a clear exit | Keep the underlying task visible |

**Decision order.** Follow the user’s constraints, the host product’s established components and the target platform’s conventions. Use the house defaults below for unresolved web decisions. Map by purpose first. An existing compact button can keep its own padding. Preserve its interaction area.

**Scope.** This is an independent synthesis of the six guides in the [source post](https://x.com/jackluos3lpo/status/2135264321584128336), with selected implementation references. The first four sections give optional web defaults. Use the host project’s existing scale where possible. The six vendor sections document their own conventions. Native points, Android dp and CSS px belong to different coordinate systems.

## Set the spacing

Use a 4 px step for small adjustments and an 8 px rhythm for groups. Name the relationship in code so a density change can affect a whole family of elements. The last three columns identify matching web values only.

| House role | CSS px | Fluent | Carbon | Atlassian |
|---|---:|---|---|---|
| flush | 0 | sizeNone | — | space.0 |
| optical | 2 | size20 | 01 | space.025 |
| caption | 4 | size40 | 02 | space.050 |
| iconLabel | 8 | size80 | 03 | space.100 |
| row | 12 | size120 | 04 | space.150 |
| inset | 16 | size160 | 05 | space.200 |
| group | 24 | size240 | 06 | space.300 |
| region | 32 | size320 | 07 | space.400 |
| section | 48 | size480 | 09 | space.600 |
| chapter | 64 | — | 10 | space.800 |

**Build a settings form.** Put a hint 4 px below its label, leave 8 px before the input and 24 px before the next field group. Give the form 16 px of inner padding. Use a 48 px break before a new topic. Let the parent set each gap once. Adding a child margin to the same edge doubles it.

**Build a button.** Center a 20 px glyph in a 24 px slot. Measure the 8 px gap from the slot to the label. With 12 px above and below the slot the control is at least 48 px tall. Allow multiline labels to increase its height. If the glyph looks off-center, shift its artwork 2 px inside the slot while keeping label starts aligned.

**Tune density.** For a dense table change row padding from 12 to 8 before shrinking type. Retain control targets and section breaks. When two groups blur together, increase the space between them one step before adding a border.

## Fit the window

Measure the available container. Reserve safe edges and persistent navigation once. For a full page use the following widths before subtracting page insets. For an embedded view use the space its host actually grants it.

| Width in CSS px | Outer inset | Tracks | Gap | Reading layout |
|---|---:|---:|---:|---|
| Below 600 | 16 | 4 | 16 | Full span, collapsible contents |
| 600 to below 960 | 24 | 8 | 16 | Full span, bounded text |
| 960 and up | 32 | 24 | 16 | Index 1–6, article 7–24 |

Center the inner grid at a maximum of 1168 px. Cap prose at 68ch. Tables may use the rest of the article. Let leftover room sit beside the text. At 1440 px the outer space is 136 px on each side.

**Calculate a span.** For inner width W, track count N and gutter G, one track is (W − (N − 1) × G) / N. A span of S tracks includes S − 1 internal gutters. At W = 1168, N = 24 and G = 16, each track is 33⅓ px. Six tracks take 280 px and eighteen take 872 px. The remaining 16 px separates them. Let CSS distribute fractions.

**Choose the switch.** A 960 px window leaves 896 px after insets. The index gets 212 px and the article 668 px. If translated navigation needs more room, collapse it earlier. For a different two-pane task, add both panes’ minimum usable widths, their gap and outer insets to find the threshold.

**Size a feed.** With 16 px gaps and a 240 px minimum card, 744 px of inner space fits two cards. Three need 752 px. Below 240 let a single card shrink to fit. Keep keyboard and visual order aligned.

## Implement and verify

The following JSON is the house web profile. Values are CSS pixels except columns, spans and the character-based prose limit. Choose the last matching minimum width. For scalable spacing divide pixel values by 16 and use rem at a default 16 px root.

```json
{
  "profile": "layout-field-guide/web-v1",
  "space": {"flush":0,"optical":2,"caption":4,"iconLabel":8,"row":12,"inset":16,"group":24,"region":32,"section":48,"chapter":64},
  "maxInner": 1168,
  "proseCh": 68,
  "minControl": 44,
  "gap": 16,
  "layouts": [
    {"min":0,"inset":16,"columns":4,"indexSpan":0,"articleSpan":4},
    {"min":600,"inset":24,"columns":8,"indexSpan":0,"articleSpan":8},
    {"min":960,"inset":32,"columns":24,"indexSpan":6,"articleSpan":18}
  ]
}
```

Use this CSS for the outer reading layout. Place the contents and article directly inside the grid. Use a disclosure for the small-screen contents. The host must supply the viewport or container width.

```css
.host { container-type: inline-size }
.layout {
  --edge: 16px;
  --n: 4;
  width: min(1168px, 100% - 2 * var(--edge));
  margin-inline: auto;
  display: grid;
  gap: 16px;
  grid-template-columns: repeat(var(--n), minmax(0, 1fr));
}
.layout > * { grid-column: 1 / -1; min-width: 0 }
.layout p { max-width: 68ch; overflow-wrap: anywhere }
@container (min-width: 600px) {
  .layout { --edge: 24px; --n: 8 }
}
@container (min-width: 960px) {
  .layout { --edge: 32px; --n: 24 }
  .layout > nav { grid-column: 1 / 7 }
  .layout > article { grid-column: 7 / -1 }
}
```

### Acceptance checks

1. At 320, 599, 600, 959, 960 and 1440 CSS px, verify page edges, track sums and wrapping. Confine necessary horizontal scrolling to labeled data regions.
2. Double the text size and try long translations, right-to-left content, empty results and a validation error. Keep actions visible and messages next to their fields.
3. Resize with a record open. Preserve selection, draft, scroll position and reachable Back navigation. Move focus to a sensible visible control if its previous owner disappears.
4. Tab through the result. Check visible focus, logical order, a 44 × 44 CSS px minimum for standalone web controls and sufficient clearance around adjacent targets.
5. Report the chosen pattern, token changes, switch rationale, widths tested and any remaining exceptions. Distinguish observed results from proposed checks.

## Apple · Layout

[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/layout) · [Structured source](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/layout.json)

Order by priority in local reading direction. Align peers, indent children, space groups apart and disclose options progressively. Use system materials and scroll edges to distinguish controls. Extend backgrounds beneath bars, preserving aspect ratio. Respect safe areas and readable-width guides.

iOS and iPadOS classify each axis independently as compact or regular. Test all four pairs across resizing, multitasking, zoom, external displays, translations and Dynamic Type. Stack views and grow rows as text expands. Preserve actions across menu, tab and sidebar transitions.

| Platform | Native guidance |
|---|---|
| macOS | Avoid camera housing and vulnerable bottom edges for essentials. |
| tvOS | Inset primary content 80 pt horizontally and 60 pt vertically per edge. Allow focus enlargement, extra title clearance and symmetrical edge previews. |
| visionOS | Support resizing, center wide layouts, inset inline models, use adjacent windows for supporting material and ornaments for controls. Allow ≥60 pt between button centers. |
| watchOS | Prefer full-width labels. Allow three glyphs per row or two short labels without scrolling. Enable rotation for shared views. |

**tvOS grids only** · Allow 40 pt horizontal gaps and ≥100 pt vertical gaps.

| Columns | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| Unfocused width (pt) | 860 | 560 | 410 | 320 | 260 | 217 | 184 | 160 |

## Google Material 3 · Choose the layout by task

[Canonical examples](https://m3.material.io/foundations/layout/canonical-examples/overview) start with a scaffold of bars, navigation rails and content panes. Choose the relationship between pieces of content first. For a short, focused task such as reviewing a basket, layer a temporary pane over the current view. Material calls this strategy *levitate*.

| Available width in dp | [Feed](https://m3.material.io/foundations/layout/canonical-examples/feed) | [List–detail](https://m3.material.io/foundations/layout/canonical-examples/list-detail) | [Supporting pane](https://m3.material.io/foundations/layout/canonical-examples/supporting-pane) |
|---|---|---|---|
| Compact, below 600 | One full-width item per row | List or detail | Below, or in a bottom sheet |
| Medium, 600 to below 840 | Add columns if items fit | Prefer one pane. Two can speed up browsing | Below, flexible width |
| Expanded, 840 to below 1200 | Usually add columns or widen items | Both panes | Leading or trailing side, 360 dp wide |
| Large, 1200 to below 1600 | Reassess item size and count | Both panes | Check contextual content still fits |
| Extra-large, 1600 and up | Reassess item size and count | Both panes | Check contextual content still fits |

Measure the live app window after rotation, resizing, split-screen changes or folding. Android classifies height independently as compact below 480 dp, medium from 480 to below 900 dp and expanded from 900 dp. A wide, shallow window can still make two panes impractical. These are [Android window classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) in density-independent pixels. Choose web thresholds by testing the content in CSS pixels.

- **Feed** fits browsing peers such as photos. Keep related items close and similarly sized. Reserve larger spans for priority items. Reflow in meaningful reading order. In [Google’s Compose example](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts), each column needs at least 180 dp. Treat that as an example.
- **List–detail** fits picking a record to inspect. In one pane, open the record and offer Back. In two, mark the selected row and update its neighbor. With nothing selected, show the list and use a placeholder for any visible second pane. On collapse, keep the open record or restore the list for a selection-only task. Preserve per-record scroll and read status. At medium widths, a bottom bar or temporary rail frees space for browsing.
- **Supporting pane** fits a document with contextual comments. The overview sketches roughly two-thirds for primary content. The specific design tab sizes the expanded side pane at 360 dp. The [Compose implementation guide](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts) also illustrates 50/50 at medium and 70/30 at expanded. Use one sizing strategy per layout. The table follows the design tab, which gives no separate large or extra-large side widths.

## Microsoft Fluent 2

[Fluent 2 · Layout](https://fluent2.microsoft.design/layout) uses proximity to group controls. Repeat gaps for peers. Isolate the priority action. Adapt spacing at component, pattern and page levels.

### Spacing and touch

Measure between bounding boxes. The base is 4. Optical corrections of 2, 6 and 10 accommodate built-in icon padding. Center uneven icons in equal slots and align text starts.

| Global token | Web px / iOS pt / Android dp |
|---|---:|
| sizeNone | 0 |
| size20 | 2 |
| size40 | 4 |
| size60 | 6 |
| size80 | 8 |
| size100 | 10 |
| size120 | 12 |
| size160 | 16 |
| size200 | 20 |
| size240 | 24 |
| size280 | 28 |
| size320 | 32 |
| size360 | 36 |
| size400 | 40 |
| size480 | 48 |
| size520 | 52 |
| size560 | 56 |

Fluent mobile touch minima are 44 × 44 px on web, 44 × 44 pt on iOS and 48 × 48 dp on Android.

### Grids and resizing

Choose fixed, stretching or mixed tracks. Use baselines for parallel text, 12 columns for divisible layouts, one bounded column for reading or modular cells for tiles. Give priority regions more tracks. Keep gutters on the 4-unit rhythm. Margins can scale proportionally.

| Class | Window width in px |
|---|---:|
| small | 320–479 |
| medium | 480–639 |
| large | 640–1023 |
| x-large | 1024–1365 |
| xx-large | 1366–1919 |
| xxx-large | ≥1920 |

Use the table’s range starts as inclusive thresholds. Fluent’s shorthand inequalities disagree at boundaries. Below 320 px the page specifies no class.

Combine fluid sizing with layout switches. Reposition a toolbar, resize margins, reflow columns, reveal optional metadata or switch from drill-down to adjacent panes.

## IBM Carbon

[Carbon · Spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview) coordinates spacing with type and the 2x Grid. Its 13 steps extend past the post’s 64 px cutoff. Pixel equivalents assume a 16 px root.

| Token | rem | px |
|---|---:|---:|
| `$spacing-01` | 0.125 | 2 |
| `$spacing-02` | 0.25 | 4 |
| `$spacing-03` | 0.5 | 8 |
| `$spacing-04` | 0.75 | 12 |
| `$spacing-05` | 1 | 16 |
| `$spacing-06` | 1.5 | 24 |
| `$spacing-07` | 2 | 32 |
| `$spacing-08` | 2.5 | 40 |
| `$spacing-09` | 3 | 48 |
| `$spacing-10` | 4 | 64 |
| `$spacing-11` | 5 | 80 |
| `$spacing-12` | 6 | 96 |
| `$spacing-13` | 10 | 160 |

### Ownership and hierarchy

Use scale values for padding and margins on either axis. Prefer a parent [Stack](https://react.carbondesignsystem.com/?path=/docs/layout-stack--overview) to set uniform horizontal or vertical gaps. Children can then move between layouts without bringing extra margins. Reserve custom gaps for exceptions.

Repeat distances for peers, tighten related items and widen section breaks before adding dividers. Give important headings more space. Dense groups need quieter surroundings so people can pick out individual items.

### Responsive spacing

Tokens stay fixed across breakpoints. Change which one applies. Carbon illustrates right padding of 16 px at 1440 px and 8 px at 768 px. Use grid gutters between columns, centering for balanced free space, a single auto margin for uneven distribution, and percentages for proportional sections or width limits.

## Atlassian Design

[Spacing](https://atlassian.design/foundations/spacing/) uses an 8px reference. The suffix gives a percentage of that reference. Use named tokens throughout a project so density changes can apply consistently. The rem equivalents assume a 16px root.

| Token | px | rem | Negative counterpart in px |
|---|---:|---:|---:|
| `space.0` | 0 | 0 | — |
| `space.025` | 2 | 0.125 | −2 |
| `space.050` | 4 | 0.25 | −4 |
| `space.075` | 6 | 0.375 | −6 |
| `space.100` | 8 | 0.5 | −8 |
| `space.150` | 12 | 0.75 | −12 |
| `space.200` | 16 | 1 | −16 |
| `space.250` | 20 | 1.25 | −20 |
| `space.300` | 24 | 1.5 | −24 |
| `space.400` | 32 | 2 | −32 |
| `space.500` | 40 | 2.5 | — |
| `space.600` | 48 | 3 | — |
| `space.800` | 64 | 4 | — |
| `space.1000` | 80 | 5 | — |

The [token catalog](https://atlassian.design/components/tokens/) lists nine code-only negatives. Insert `negative.` before the suffix, as in `space.negative.200` (−16px). Try the Bleed primitive first for extending past padding. Reserve explicit negative values for intentional overlap or offsets.

### Choose by relationship

- **0–8px** fits compact controls, small icon labels, cell padding, adjacent buttons, close card text and the gap beneath a menu trigger.
- **12–24px** suits roomier cards, button insets and the distance from an avatar to its text.
- **32–80px** separates major page regions or aligns content inside large elements.

Repeat gaps for rows of equal importance. Keep steps of one action close. Give a priority item more space or size to direct attention. Check the visible edges of artwork and adjust by a small scale step if the composition looks uneven.

## Ant Design

[Layout specification](https://ant.design/docs/spec/layout/) · [Grid component](https://ant.design/components/grid/)

Use a shared design canvas for handoff. Ant works at 1440 and mentions 1280, 1366, 1440 and 1920 as desktop widths. In a sidebar layout, hold navigation steady and let the work area grow. In a centered layout, shrink outer whitespace to a minimum before squeezing content.

Use an 8-unit base. In the [grid illustration](https://gw.alipayobjects.com/zos/rmsportal/YPUZpPCzFgQHVxXCIAzq.png), a 1440 canvas contains a 1168-wide region. Describe each fluid block by its first and last columns. Specify fixed areas, gutter and column widths. Prefer even dimensions where practical.

### Numbers from the diagrams

The [scale graphic](https://gw.alipayobjects.com/zos/rmsportal/ZBeDQMLMHLRfmUlUaaII.png) includes 4, 12 and 20 despite the text describing multiples of eight.

| Series | Dimensions in order |
|---|---|
| Blue | 4, 16, 24, 40, 64, 104, 168, 272, 440, 720, 1152, 1920 |
| Red | 8, 12, 20, 32, 48, 80, 128, 208, 336, 552, 896, 1440 |

The [nine examples](https://gw.alipayobjects.com/zos/rmsportal/QWsZUeuqYGQJqJxIPHOx.png) use a 64-high header. Read these widths left to right. Some narrow edges are inferred from the 1440 total.

| Row | Left example | Middle example | Right example |
|---|---|---|---|
| 1 | 64 + 16 + 64 + 128 + 1152 + 16 | 208 + 48 + 16 + 1152 + 16 | 272 + 896 + 272 |
| 2 | 208 + 720 + 48 + 24 + 440 | 16 + 128 + 1152 + 128 + 16 | 208 + 48 + 16 + 896 + 16 + 48 + 208 |
| 3 | 272 + 1152 + 16 | 16 + 104 + 1200 + 104 + 16 | 168 + 168 + 720 + 48 + 64 + 272 |

In Ant’s component, place content in Col children of Row. Use one to four main blocks. Spans totaling more than 24 wrap a whole block by default. Three peers take eight tracks each. Keep gutters stable within a width range and let tracks absorb the difference.
