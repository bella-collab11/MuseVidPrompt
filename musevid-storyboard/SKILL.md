---
name: musevid-storyboard
description: Plan or revise a music video from a track, lyrics, or a creative brief. Use for timed storyboards, keyframe and motion prompts, or selective performance cues. Does not render media.
---

# MuseVid Storyboard

Respect the user's format, language, and existing edits. For a full plan, deliver storyboard.md and plan.json. For a partial rewrite, preserve unaffected shots and check both surrounding cuts.

- Identify the source range, aspect ratio and story or performance intent. Inspect supplied audio when supported. Use actual section changes or lyric timestamps where available. If only text is available, label timing provisional and avoid claiming measured beats.
- Pick a recurring detail that changes meaning by the end. Define the performer, wardrobe, location and light once. Repeat necessary identifiers in each standalone still prompt.
- Place cuts on meaningful changes in sound or action. For each shot, write the visible opening frame in still and a physically achievable action, camera move and end state in motion. Carry direction, gaze or a matching shape across cuts. Mark lipSync true only for visible singing with aligned vocal timing.
- In storyboard.md, show the concept, timing assumptions, source timecodes, shot purpose, both prompts and performance cues. Review the first and last frames across each cut.
- In plan.json, use a nonempty title and aspectRatio string, integer sourceStartMs >= 0, positive integer durationMs and a nonempty shots array. Each item needs a unique string id, integer startMs and endMs relative to the excerpt, nonempty strings cue, still and motion, and boolean lipSync. Cover [0, durationMs) in order without gaps or overlaps.
- Run python3 scripts/check.py /path/to/plan.json from this skill folder when available. Fix issues and rerun. Report any unverified timing. The JSON is a local working format. For MuseVid, offer the individual prompts for manual use.
