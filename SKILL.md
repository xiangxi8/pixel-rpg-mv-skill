---
name: pixel-rpg-mv
description: Pure-code 16-bit Pixel RPG Storytelling Music Video generator (1280x720 @ 24fps, @许愿池已打烊 style). Every MV opens with an auto-generated game title card (song name, artist, blinking PRESS START), then translates song lyrics into interactive retro game UI metaphors (diverging life graph, Charm vs Sincerity vanity stat bars, classroom chalkboard, split late-night rooms, unsent mobile chat draft, rainy crosswalk, RPG save-slot menu, starry teacher's-field sky, handwritten love letter, graduation caps) with crisp 1-bit pixel Chinese karaoke lyrics, smooth scene crossfades, and built-in royalty-free 8-bit Y2K ballad or custom MP3/FLAC audio.
---

# Pixel RPG MV Skill (`pixel-rpg-mv`)

Produce viral retro 16-bit pixel-art RPG storytelling Music Videos (`1280×720 @ 24fps`, `@许愿池已打烊` style) using 100% pure local code — zero video-API spend, zero hand-drawn animation frames, razor-sharp integer-scaled pixel art (`320×180 × 4`).

## When to Use This Skill
- Turning nostalgic pop songs (or original tracks) into deeply emotional pixel-art RPG narrative MVs where every lyric becomes a clever retro game UI metaphor.
- Batch-generating pixel MVs for fan song requests simply by supplying a custom `--audio song.mp3` (MP3/WAV/FLAC all work) and a timed `storyboard.json`.

## Core Architecture
1. **Pixel RPG Scene Engine** (`scripts/pixel_rpg_engine.py`):
   - Native `320×180` pixel-locked canvas upscaled `4×` via `NEAREST` to `1280×720` (zero blur).
   - Crisp 1-bit un-antialiased Chinese pixel bitmap typography (`simsun` embedded pixel glyphs).
   - Persistent bottom RPG dialogue lyric bar with a slim speaker-colour tick (他 gold / 她 pink / 合 lavender, no text tag) and progressive karaoke wipe; **auto-fits any lyric length** (16/14/12/10px then ellipsis) so long lines never truncate.
   - **Opening cover card (on by default, first 3.2s)**: a game title screen with four art themes so two songs never open the same way — `night_city` (night sky, skyline, gold frame), `piano_rain` (cold blue rain, piano keyboard, glowing key), `sunset_film` (warm sunset, sinking sun, film-strip sprockets), `school_bell` (dusk over a school gate: wires, paper plane, gate silhouette with one figure waiting outside and one already inside). Gold-framed panel with song title / artist / subtitle, blinking `PRESS START`, fade-up from black, then a dip-to-black hand-off into scene #1. Title & artist are auto-inferred from the `--audio` filename (`周杰伦 - 暗号.flac` → 「暗号」/ 周杰伦).
   - **65 reusable storytelling templates** (see `references/scene_templates.md`): the v1 game-UI metaphors (`classroom_2010`, `split_rooms`, `life_divergence_graph`, `vanity_stat_bars`, `chat_window`, `save_slots_finale`, `rain_crosswalk` …), v3 romance beats (`starry_night`, `love_letter`, `graduation_day`, `piano_stage`, `rewind_clock`), the 24-location pack (`train_window`, `subway_platform`, `convenience_store`, `vinyl_record`, `seaside_waves` …) and the campus-story pack (`alley_apartment`, `exam_results`, `campus_gate`, `part_time_shop`, `bento_kitchen`, `shoulder_pass`, `earphone_girl`, `classroom_window`, `classroom_dusk`, `desk_lamp_letter`, `calendar_flip`, `shadow_walk`, `letter_mailbox`, `school_gate_wait`, `guitar_tree`, `crowd_search`, `balloon_confession`, `walk_away_far`, `alarm_clock_dawn`, `corner_encounter`).
   - **Two transition modes**: top-level `"xfade_s": 0.3` + `"xfade_mode": "wipe"` (default) slides the new shot in with a 1px light seam — pixel-native and it never double-exposes the two scenes' labels. `"blend"` keeps the classic crossfade. Set `xfade_s: 0` to hard-cut.
2. **Audio Engine** (`scripts/pixel_mv_audio.py`):
   - Built-in royalty-free 8-bit Y2K Mandopop-style Canon ballad synthesizer (electric piano, chiptune lead with ping-pong delay, warm strings, lo-fi groove) for copyright-safe demos.
   - Seamless `--audio path/to/song.mp3|.flac|.wav` ingestion (any format ffmpeg can decode) to render MVs for any real song.
3. **Fast CLI Renderer & QA Validator** (`scripts/render_pixel_mv.py`, `scripts/qa_verify.py`):
   - **Validates the storyboard first**: unknown `type`, missing keys, `end_s <= start_s`, or overlapping scenes fail fast with clear messages; timeline gaps only warn.
   - Renders 1,200+ crisp pixel frames in ~10 seconds on CPU, exports H.264/AAC MP4, a **scene-labeled contact sheet** (`#n type` stamps), and README GIF, then validates loudness & codec compliance.

## Production SOP

### Step 1: Author a `storyboard.json`
See [references/scene_templates.md](references/scene_templates.md) for all 21 scene schemas + per-template extras. Map each lyric phrase (`start_s` → `end_s`, `speaker`: `"他"` / `"她"` / `"合"`) to a contrasting game-UI visual metaphor. Keep scenes contiguous (validator enforces no overlap).

**The opening cover is automatic** — you do not add a scene for it. It takes the first `cover.duration_s` (default `3.2s`) of the timeline, so start scene #1 at `0` and let the intro of the song play under the card. Customize it with the top-level `cover` block:

```json
"cover": {"art": "night_city", "title": "暗号", "artist": "周杰伦", "subtitle": "八度空间", "duration_s": 3.2, "tag": "PIXEL RPG · STORY MV"}
```

`art` picks the opening visual: `night_city` (default, night sky + skyline), `piano_rain` (rain + piano keyboard, cold blue), `sunset_film` (sunset + film sprockets, warm orange). Give each song its own so a batch never looks same-y.

Rules: `cover.enabled: false` removes it; `--no-cover` / `--cover-seconds 4` / `--artist 周杰伦` override it from the CLI; if scene #1 turns out to be shorter than the card, the renderer warns you. If the board's first scene is already `type: "cover_title"`, the automatic card switches itself off (no double title).

### Step 2: Render with Built-In 8-Bit Ballad or Your Own Song
```bash
# Built-in royalty-free 8-bit Y2K ballad demo
python .agents/skills/pixel-rpg-mv/scripts/render_pixel_mv.py \
  --config examples/unsent_draft/storyboard.json \
  --output out/unsent_draft.mp4 \
  --contact-sheet out/unsent_draft_sheet.jpg

# Using your own song (MP3 / WAV / FLAC)
python .agents/skills/pixel-rpg-mv/scripts/render_pixel_mv.py \
  --config my_song/storyboard.json \
  --audio my_song/track.flac \
  --output out/my_pixel_mv.mp4
```

### Step 3: Run Automated & Visual/Audio QA
```bash
python .agents/skills/pixel-rpg-mv/scripts/qa_verify.py out/unsent_draft.mp4
```
Inspect the contact sheet to confirm razor-sharp 1-bit pixel Chinese text, clean karaoke lyric contrast, and zero UI overlap.

## Storyboard Skeleton
```json
{
  "title": "歌曲名 · 像素 MV",
  "artist": "周杰伦",
  "fps": 24, "scale": 4, "bpm": 96.0, "xfade_s": 0.3,
  "cover": {"art": "night_city", "duration_s": 3.2, "subtitle": "八度空间"},
  "scenes": [
    {"type": "radar_avoid", "start_s": 0.0, "end_s": 15.0, "speaker": "合", "lyric": ""},
    {"type": "classroom_2010", "start_s": 15.0, "end_s": 30.0, "speaker": "他",
     "lyric": "第一句歌词", "submode": "dunk", "date_label": "2014年 · 高中",
     "chalk_right": "好好学习", "scoreboard": "成绩 0:0 大学", "scoreboard_after": "没考上 2:0 大学"}
  ]
}
```
