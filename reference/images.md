# Image generation

Use this workflow only for authorized asset work. These are production preferences from earlier projects. Confirm availability and project-specific settings. Keep prompts and references private unless cleared for sharing.

See [named image prompts](../prompts/README.md) for reusable templates and background settings. For a generated 3D model, follow the [Tripo workflow](tripo.md). For a character that acts, see [playable puppets](puppets.md).

## Choose the tool

| Job | First choice |
|---|---|
| Style, key art, logos, architecture, atmosphere | GPT Image in ChatGPT |
| Character sheets, seamless textures, PBR maps, precise layouts, targeted edits | Nano Banana 3 (NB3) |
| 4K, 8K or transparent finals | NB3 in Google AI Studio |
| The owner is away from their Mac and 2K is sufficient | Cloud NB3 in Antigravity |

For side-by-side comparisons, give both models identical prompts and references. The director can choose within delegated authority. Honor any choice the owner has reserved.

For PBR maps, paint all materials of one character on a single sheet and turn that sheet into height and roughness. Separate pictures per map did not line up. See [the pipeline](pipeline.md), step 4.

## Coordinate on GitHub

When authorized, keep the batch issue text-only. Use separate task and asset review threads as described in [Agent Kit](https://github.com/stevencasteel/agent-kit/blob/main/guides/github.md). Read the latest comments and claim the asset before starting. Without issue access, leave a handoff on your branch and confirm ownership with the lead before rendering.

- **Lead** assigns asset IDs, owners, dimensions, background, intended use and acceptance checks.
- **Cloud agents** prepare prompts, ordered references and layout guides, then review results on separate branches. Link inputs and proofs at specific commits.
- **One local operator** drives the owner’s authorized Chrome session for ChatGPT and AI Studio. Limit local agents to three including the lead. Run up to two renders concurrently, only one for 8K. Use and close only your own tabs.

Link the draft PR and asset review thread when ready. Keep previews in the asset thread.

```text
Asset ID | owner | claimed / rendering / blocked / review / approved | branch + commit | links | next action
```

## Generate and verify

- Give each reference one job. Attach in order. Show placement with a blockout. For edits, use a marked copy and clean crop. Change one thing per pass.
- **AI Studio** resets each chat. Confirm NB3, search off, Medium thinking, ratio, resolution, background and output mode. For 4K and 8K jobs, look after two minutes, then every minute. Download as soon as it is ready. Save the private chat URL. Recover lost results from the library.
- **ChatGPT** gets a fresh chat per picture. Clear drafts, attach identity first when relevant and send one paragraph.
- **Antigravity** requires checking actual cloud execution and output size.
- Stop and report quota, sign-in, terms, upgrade or billing prompts. Never accept terms or pay. One run per image per selected tool. The owner approves retries and replacements.
- Open the download. Check dimensions, transparency and fit at use size under the real UI. Inspect GPT hands and anatomy, sheet consistency, tiled seams and PBR alignment under moving light.
- Version the untouched original, matching prompt text file, ordered references, model, settings and preview together. Never overwrite prior versions.

## Prepare and review the art

GPT Image often produced stronger atmosphere in prior comparisons. NB3 was often more consistent on technical layouts. Confirm each result rather than relying on that tendency. For side-by-side runs compare actual dimensions, pose, style, alignment and the amount of cleanup required.

Use concrete forms and assign each color a purpose. Keep counts small and remove words that might leak into the picture. Give each uploaded reference a distinct role. For a targeted edit, identify the marked copy as instructions and the clean crop as source art. Compare unchanged edges after every edit.

For a new gameplay background, agree on camera framing once. Build a neutral guide with real foreground elements, feet, UI and movement lanes. Check the composition under the live overlay at play size before asking for a clean plate. Remove temporary objects and their shadows and reflections while preserving the original camera and lighting. Separate moving elements when needed.

## Prior AI Studio starting settings

Turn search off and use Medium thinking when available. Confirm settings on each fresh chat. These presets came from one production workflow.

| Asset | Aspect | Resolution | Background | Output |
|---|---|---|---|---|
| Character sheet | 3:2 | 8K | Opaque | Images and text |
| Standing sprite | 2:3 | 8K | Gray | Images and text |
| Individual pose | 2:3 | 4K | Transparent | Images only |
| Four-frame strip | 21:9 or 4:1 | 8K | Transparent | Images only |
| Room or stage | 16:9 | 8K | Opaque | Either |

Keep each original with its matching prompt text, reference order, model, settings and proof. Save private recovery URLs outside shared repositories. An earlier Antigravity trial had a 16:9 width limit. Check the live session before promising a wider format.
