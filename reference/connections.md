# When the obvious fix could make things worse

[Review guide](../START.md)

Read across disciplines when the symptom has more than one plausible cause. Compare the same moment under the same conditions. Use a preview or reversible test before changing production assets.

| Symptom | Separate the causes | Preserve |
|---|---|---|
| A hit feels late | Compare input, state change, first displaced pose, damage and sound onset on one timeline. If the state starts on time, try moving the cue before touching input code. [04](../guides/04.md) · [03](../guides/03.md) · [10](../guides/10.md) | Combo timing, network state and cancellation windows |
| The player takes damage outside a warning | Overlay collision at the damage tick. Check the edge from the actual camera on slopes, through effects and just before detonation. [07](../guides/07.md) · [04](../guides/04.md) | Mechanical range and enough warning time |
| The scene lacks depth | Compare large value groups in grayscale, then disable fog and post-processing separately. Check overlap and scale before adding detail. [01](../guides/01.md) · [05](../guides/05.md) · [06](../guides/06.md) | Silhouette and intended mood |
| The hero disappears in motion | Compare a still, motion without particles and a full encounter. Inspect silhouette, background contrast, trail buildup and temporal smearing. [02](../guides/02.md) · [07](../guides/07.md) · [12](../guides/12.md) | Recognition across skins, maps and quality settings |
| Players miss a route | Observe the first hesitation without hints. Check the approach, competing lights, movement affordances and whether the objective was understood. [05](../guides/05.md) · [09](../guides/09.md) · [11](../guides/11.md) | Optional exploration and deliberate mystery |
| Menus feel slow | Compare time to focus, action acceptance, visible response and completion. Try keyboard and controller, reduced motion, longer labels and fast repeated input. [08](../guides/08.md) · [03](../guides/03.md) · [12](../guides/12.md) | Orientation, cancellation and protection from double actions |
| Combat feels weak | Compare contact pose, audio transient and reaction before adding hitstop, shake or flash. Try each channel alone and in combination. [03](../guides/03.md) · [04](../guides/04.md) · [10](../guides/10.md) | Input response, comfort and clarity during repeated hits |
| A progression step feels unfair | Separate failure to perceive, understand, execute and recover. Inspect what was taught, resources on arrival, retry cost and load time. [09](../guides/09.md) · [11](../guides/11.md) · [12](../guides/12.md) | Earned difficulty and meaningful choice |

## What transfers from other disciplines

Each external practice answers a design question. Keep the limits in the last column.

| Discipline | Useful question | Where the analogy stops |
|---|---|---|
| Theme parks | What is hidden, glimpsed and finally revealed? | Players can reverse direction or break the intended route. |
| Architecture | Where do paths, edges and landmarks meet? | Camera clearance and movement speed change perceived scale. |
| Landscape architecture | What accounts for the distribution of vegetation and wear? | Preserve sightlines and collision clarity. |
| Museums | What should be understood at a glance, and what rewards a pause? | Reading cannot be assumed during play. |
| Airports | Is the correct choice visible at the junction and confirmed beyond it? | Deliberate uncertainty can be part of exploration. |
| Cartography | Can shape and value carry the distinctions if color fails? | A moving map must survive zoom and rotation. |
| Film | What deserves the light in this shot? | A player-controlled camera can leave that shot. |
| Photography | Which edges, exposures and planes compete with the subject? | A pleasing crop can hide the next action. |
| Theater | Can blocking and posture convey intent across the room? | A player can interrupt the performance. |
| Comics | Do the key poses alone communicate the action? | A player cannot always choose the reading speed. |
| Magic | Where will movement draw attention first? | Never hide the information needed for a fair response. |
| Graphic design | Which things belong together and what reads first? | Hierarchy must adapt to live state and language. |
| Industrial design | Does form suggest use and does the result confirm it? | Digital controls need explicit state feedback. |
| Automotive displays | What can be understood in a glance away from the action? | Road regulations do not specify game HUD dimensions. |
| Toys | What invites immediate experimentation? | Digital objects lack natural tactile feedback. |
| Sports broadcasting | Can someone rejoin and understand the state quickly? | Spectator graphics can obstruct active play. |
| Music production | What should occupy the foreground now? | Events may overlap in unpredictable combinations. |
| Casinos | Does feedback accurately communicate the outcome and cost? | Avoid celebrating losses and exploiting compulsive behavior. |
