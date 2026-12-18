# Fix a shot before spending another render

Keep the same reference and timing while testing one change. Compare the first frame, last frame and cut into the next shot. These are writing exercises, not measured model benchmarks.

| Symptom | Vague instruction | Replacement | Check |
|---|---|---|---|
| Wardrobe shifts | The same singer walks outside. | Adult singer with a dark bob, navy knee-length coat and two silver buttons per cuff steps onto the platform. | Are both cuffs and the hem consistent with the indoor shot? |
| Too much action | She walks in, changes, dances and leaves in three seconds. | Frame the doorway. One red boot steps over the threshold and stops. | Is the heel fully planted before the cut? |
| Unstable camera | Zoom out while pushing in and orbiting. | Keep focal length fixed. Dolly back until both empty chairs enter frame. | Do the chairs slide into view without the horizon turning? |
| Weak chorus | Make the chorus more epic. | End the verse tight on a bow touching one string. Cut wide on the downbeat to reveal a full string section. | Is the first wide frame aligned with the downbeat? |
| Awkward lip sync | Make every scene sing. | Hold the front-facing vocal close-up through the sung vowel. Cut to the drummer during the breath. | Is the mouth visible for every synced syllable? |
| Lost screen direction | Follow the runner around the corner. | Exit right at the alley. Enter from the left edge on the next street and continue right. | Does the runner appear to turn back? |
| Cropped vertical shot | Crop the duo to portrait. | Place the pianist low in the foreground and the singer above the near shoulder. | Can you still see both faces in 9:16? |
| Inconsistent light | Make it atmospheric. | Keep one amber window on camera left. The right cheek stays in cool shadow across the cut. | Does the shadow change sides? |

## A timing repair you can reproduce

In [The Last Wash](../examples/plan.json), move the second cut from 10 to 9 seconds. Change the second shot's endMs and the third shot's startMs to 9000. Run the checker below from the repository root. If you only change the first value, it detects the one-second gap.

```bash
python3 musevid-storyboard/scripts/check.py examples/plan.json
```
