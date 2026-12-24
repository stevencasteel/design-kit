# Tripo · Reference image to 3D model

These settings come from a six-model production run. Check current controls and prices in [Tripo Studio](https://studio.tripo3d.ai) before starting.

## Before spending credits

Use one isolated object on [flat gray](../prompts/images/cutout-gray.md). Group front and back references as one model. Preserve the originals. List the parts that need independent movement or color changes and agree on an output folder.

Check the balance and get approval for the batch total. Run each authorized paid step once. Stop on login, paywalls, unexpected charges or a clearly wrong result. Never retry a paid step without approval.

## Make the model

1. **Image to 3D** — Choose HD Model. Leave Generate in Parts and 8K Texture off. Save the model ID and private workspace link for recovery. Rotate the result and check for missing features before spending more.
2. **Segment** — Choose Custom. Replace the suggested grouping with an explicit list based on the actual model. Inspect the colored parts from all sides. **Save and wait for saving to finish before leaving Segment.**
3. **Fill Parts** — Use AI Completion if free. A countdown can linger at one second. Check the actual result before resubmitting anything. If completion costs extra, use a free Quick Cap only when flat closures are acceptable. Inspect exposed patches for holes and color mismatches.
4. **Retopo** — Start with Quad, Smart Mesh on and a 10,000 polygon target. Verify the resulting topology and record the actual face count before exporting.
5. **Export** — For editable quads, use FBX with the Blender preset, 1K textures and Pack UV off. Download one archive at a time. Match its contents to the model, then keep the ZIP and extracted files together in a new model folder. Leave Blender repairs for a separate task.

## Custom segmentation prompt

> Separate the clock tower into individual parts. Keep the tower body intact. Separate the roof, base and door from the body. Make each clock face its own part. Make each clock hand its own part, separate from its face and from the other hand.

Name repeated pieces individually and say which touching surfaces must separate. Check for fused parts and unintended cuts across the body.

## Handoff

Record the model ID, exact prompt, fill method, face count, output path, credits spent and visible defects. Compare the part list with the exported model and report both counts when they differ. Mark anything you could not verify.
