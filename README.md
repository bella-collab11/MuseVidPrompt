[简体中文](README.zh-CN.md)

# MuseVid AI Music Video Guide

[MuseVid AI](https://musevid.ai/) brings lyric writing, music generation, character design and music video production into one workflow. Start with a line of lyrics or upload a finished track and review the storyboard before rendering.

Follow a 15-second example from the first lyric idea to the final cut. Copy the prompts into the web tools or use the optional local skill to plan your own shots.

**[Make a music video](https://musevid.ai/music-to-video) · [Generate a song](https://musevid.ai/ai-music-generator) · [Read the storyboard](examples/storyboard.md)**

## Start with what you have

| Your starting point | MuseVid tool | First decision |
| --- | --- | --- |
| A story idea | [AI Lyrics Generator](https://musevid.ai/ai-lyrics-generator) | Pick a narrator. Compare two choruses and keep the line you can sing twice. |
| Finished lyrics | [AI Music Generator](https://musevid.ai/ai-music-generator) | Choose custom lyrics and describe how the chorus should sound different from the verse. |
| A recurring character | [AI Character Turnaround](https://musevid.ai/ai-character-turnaround-generator) | Use a photo or description to explore the same outfit and silhouette across six views. |
| A recorded song | [Music to Video](https://musevid.ai/music-to-video) | Upload an MP3, WAV or M4A, pick a video type and aspect ratio, then review the storyboard. |

## Choose a video type

| Type | When to use it | Direction to try |
| --- | --- | --- |
| Story MV | The lyrics suggest a place or a turning point. | The last train leaves a bouquet on an empty platform. A cleaner picks it up. Cut to the flowers in a jar on a breakfast table. |
| Performance MV | The singer or band carries the song. | Start over the pianist’s shoulder. Cut to the singer on the first snare hit. Pull back on the last sustained note to reveal the rehearsal room. |
| Animation MV | The rhythm suggests an impossible movement. | Build a seaside town from cut paper. On each bass note, one house folds into a boat until the whole street floats toward the moon. |

## A 15-second storyboard · The Last Wash

**Someone finds a scarf. Its owner comes back.** Can the audience follow the exchange without dialogue? This original exercise uses provisional cut points. Move them to fit your recording.

| Time | What we see | Why cut here? |
| --- | --- | --- |
| 00:00–00:05 | A red scarf drops against the round window of a washing machine. | The last half turn of the drum carries the rhythm before the vocal. |
| 00:05–00:10 | A woman in a navy coat folds the scarf beside an empty yellow chair and glances up. | The first vocal brings us to a wide shot, skipping the time it takes to unload the machine. |
| 00:10–00:15 | A stranger raises a hand outside the glass door. The woman lifts the scarf. | Cut over her shoulder on the hook. Shift focus from the hand to the scarf. |

### Copy the creative brief

**Lyrics**

> Write four verse lines and a two-line chorus from the perspective of someone who found a scarf. Mention a coin, a dryer and an empty chair. Let “Did you forget something?” sound like a practical question the first time and a reason to stay the second.

**Music**

> Warm indie pop at 96 BPM. Open with a close vocal, muted guitar and a coin-like percussion hit. Widen the chorus with layered harmonies. Leave one beat of silence after the last word.

**Character**

> Adult woman with a dark bob, straight navy overcoat, two silver buttons on each cuff and black ankle boots. Neutral pose on light gray. Keep the hem and haircut consistent across views.

**Video**

> A midnight laundromat under cool fluorescent tubes. Follow a red scarf from the washer to a woman’s lap and finally up toward a stranger at the glass door. Echo the drum with a circular decal on the door. Save the strongest focus shift for the raised hand.

[Opening frames and motion prompts](examples/storyboard.md) · [Structured shot data](examples/plan.json)

## Review the storyboard before rendering

- **Story.** Hide the captions. Can you tell who came back for the scarf? If the ending feels abrupt, introduce the stranger in the background of shot two.
- **Continuity.** Compare the coat, scarf and door position across cuts. Revise the description of the shot where the mismatch starts.
- **Framing.** In 16:9, keep the empty chair beside the woman. For 9:16, place the chair behind her and frame the stranger above her shoulder.
- **Timing.** If the hook arrives at nine seconds, end shot two at 9000 ms and start shot three there too.

## Optional local storyboard skill

Use `$musevid-storyboard` to draft a readable storyboard.md and a plan.json for editing or scripting. You can use all the web prompts above without installing anything.

## Install

From the repository root, copy the skill into Codex or Claude Code. Choose the command for your agent.

```bash
# Codex
mkdir -p ~/.codex/skills
cp -R musevid-storyboard ~/.codex/skills/

# Claude Code
mkdir -p ~/.claude/skills
cp -R musevid-storyboard ~/.claude/skills/
```

For WorkBuddy or another agent, provide [SKILL.md](musevid-storyboard/SKILL.md) as instructions and keep the scripts folder alongside it. Local planning needs no MuseVid account or API key.

## Try it

```text
Use $musevid-storyboard to plan 00:25–00:40 of song.wav in 16:9.
Connect three shots with a recurring light. Save both output files.
```

```text
Use $musevid-storyboard to reframe my plan.json for a 9:16 teaser.
Keep the cuts and wardrobe. Only use lip sync on the chorus close-up.
```

## Check a plan

Run the included example with Python 3. Replace the path with your own plan to check it.

```bash
python3 musevid-storyboard/scripts/check.py examples/plan.json
# OK: 3 shots, 15000 ms
```

The script checks timing continuity, total length, unique IDs and required fields. Listen back to confirm the cuts land on the music.

## FAQ

**Can I import the JSON?** This repository uses its own local planning format. On the website, adapt the relevant shot descriptions for the video idea field.

**Where should I keep unreleased material?** Keep recordings, reference photos and client files out of public repositories. Review the [privacy policy](https://musevid.ai/privacy-policy) and [terms](https://musevid.ai/terms-of-service) before using the web tools.

**Where can I see finished videos and check costs?** Explore songs and videos on the [MuseVid homepage](https://musevid.ai/). See [plans and pricing](https://musevid.ai/pricing) for current allowances.

This repository contains a public guide, original examples and a standalone planning utility. MuseVid platform source code is outside its scope.
