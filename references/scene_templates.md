# Pixel RPG MV Scene Templates v3.1 (`storyboard.json`)

## Opening Cover (automatic, v3.1)

Every render opens with a game title screen for `cover.duration_s` (default **3.2s**), covering the intro of the song. No scene needed — it is injected by the engine.

| Field | Meaning |
| :--- | :--- |
| `title` | Song name, big gold-framed line (auto-shrinks 20→16→12px, never clips) |
| `artist` | Artist line |
| `subtitle` | Small grey third line (album / edition / your own note) |
| `tag` | Top line, default `PIXEL RPG · STORY MV` |
| `foot` | Bottom-left stamp, default `16-BIT` |
| `duration_s` | Card length in seconds (default `3.2`) |
| `art` | Opening visual: `night_city` (default) / `piano_rain` / `sunset_film` |
| `enabled` | `false` removes the card entirely |

**Art themes** (same panel geometry, different world + palette):
- `night_city` — night gradient, twinkling stars, crescent moon, skyline with lit windows, gold frame.
- `piano_rain` — cold blue rain streaks, far windows, piano keyboard along the floor with one key glowing, silver-white frame.
- `sunset_film` — warm sunset gradient, drifting clouds, sun sinking behind the horizon under the card, film-strip sprockets down both edges, amber frame.

Shared behaviour: blinking `PRESS START` + bobbing cursor, fade-up from black, then a dip-to-black hand-off into scene #1 (no double-exposed text).

`title` / `artist` fall back to `config.title` / `config.artist`, then to the `--audio` filename (`周杰伦 - 暗号.flac` → 「暗号」/ 周杰伦; `未知歌手 - 等你下课_周杰伦_128K.mp3` → 「等你下课」/ 周杰伦). CLI overrides: `--no-cover`, `--cover-seconds 4`, `--cover-title`, `--artist`.

## All 21 Built-in Director Templates
| Type | Visual Metaphor & Motion Gag |
| :--- | :--- |
| `cover_title` | Same title screen as the automatic cover, usable as a normal scene when you want it mid-video |
| `vanity_stat_bars` | Bulb-lit mirror with live 5-stage progressive makeup on face, `+10` / `-20` floating popups, `魅力` rising vs `真心` draining |
| `selfie_reaction` | Diagonal split screen: winking selfie (`她的自拍`) vs boy tapping heart (`+1` flying heart + `"嗯...很美"` bubble) |
| `disco_to_gameboy` | Spinning disco ball & neon laser dance floor -> comedy cut to green GameBoy `"脑补中"` faceplant (`"啪"`) |
| `transform_cut_redline` | 3-stage outfit flash (`"变身!"`) -> white stage tangled red yarn (`"纠结"`) snipped by scissors (`"咔!"`) -> `"何必纠结"` |
| `radar_avoid` | City street map HUD (`"距离 4.0km / 隐身模式"`) with boy & girl dots dodging each other |
| `glass_door_glitch` | Glass-door double-take (`"! !"`) -> close-up RGB-split pixel Glitch flashback to 2009 bare-faced ponytail (`"素颜 100%"`) |
| `classroom_2010` | `submode="crossout"` crosses out 3 cosmetics (`✕ ✕ ✕`); `submode="dunk"` dunks into trash can, flips scoreboard `0:0 -> 2:0`, `"进球!"` + dual cheering |
| `storm_street_scroll` | Full-screen lightning flash (`"轰隆"`) -> horizontally scrolling storefronts (`奶茶/文具/书店/冰室`) + shared umbrella + crying-mascara bystander + `"噗/哈哈"` |
| `memory_burial` | 4 Polaroids (`喜/怒/哀/乐`) snapping in -> dropping into cardboard box labeled `"昨天"` |
| `vhs_no_signal` | Camcorder `▶ PLAY` 2009 meadow memory -> sudden static snow -> retro blue TV screen `"NO SIGNAL / 无法返回 · 从前"` |
| `split_rooms` | Synchronized late-night clocks (`23:47`), DAW equalizer studio vs vanity mirror room |
| `life_divergence_graph` | Polaroid shared memory splitting into rising pink charm line vs falling yellow indie-music line |
| `chat_window` | Retro phone chat bubbles + read receipt + bottom draft typing out and deleting itself unsent |
| `rain_crosswalk` | Framed rainy night street, yellow umbrella, dotted eye-contact sightline |
| `save_slots_finale` | RPG `"- 读取存档 -"` bouncing cursor -> starry twin portraits under pixel fireworks |
| `starry_night` | **NEW** Night gradient + twinkling stars + crescent moon + periodic shooting star; two chibis on a blanket (`place_label`, `star_word`) |
| `love_letter` | **NEW** Warm desk-lamp glow, paper with handwriting drawn line-by-line, pen & heart wax seal (`to_label`, `label`) |
| `graduation_day` | **NEW** Blue sky, school building, red banner (`banner`), spinning mortarboards thrown up + confetti (`year_label`) |
| `piano_stage` | **v3.2** Spotlit grand piano side view, keys with two lighting up, music notes drifting upward (`label`) |
| `rewind_clock` | **v3.2** Big wall clock whose hands sweep counter-clockwise + a film strip of remembered frames below (`label`) |

## Common Scene Fields
- `type` (required): one of the 21 templates above.
- `start_s` / `end_s` (required): float seconds; must not overlap (a gap logs a warning).
- `speaker`: `"他"` (gold) / `"她"` (pink) / `"合"` (lavender) — colours the slim tick on the left of the lyric bar and the progress line (no text tag).
- `lyric`: bottom RPG dialogue line. **Auto-fits** any length (picks 16/14/12/10px, then ellipsizes) with typewriter pop-in + karaoke wipe.

## New in v3.0 / v3.1
- **Smooth crossfade between scenes**: set top-level `"xfade_s": 0.3` (or per-scene `xfade_s`) — default render injects `0.30s` unless disabled with `0`.
- **Storyboard validation**: unknown `type`, missing keys, `end_s <= start_s`, or overlapping scenes fail fast with a clear message; timeline gaps only warn.
- **Scene-labeled contact sheet**: each cell stamped `#n type`, sampled mid-scene (transition-safe); the cover card is cell `#0`.
- **Automatic opening cover** (v3.1): title card with song/artist auto-inferred from the audio filename, `cover.duration_s` clamped so it can never swallow a short MV, and a warning if it would hide scene #1.

## Per-template extras
- `classroom_2010`: `submode` (`crossout`/`dunk`), `date_label`, `duty_label`, `chalk_right`, `scoreboard`, `scoreboard_after`
- `split_rooms`: `clock`
- `life_divergence_graph`: `split_word`, `top_label`, `bot_label`
- `chat_window`: `chat_title`, `messages` (`[{from,text,at}]`), `draft`
- `rain_crosswalk`: `whisper`
- `save_slots_finale`: `saves` (`[[title, sub], ...]`)
- `selfie_reaction`: `reply_bubble`
- `vanity_stat_bars`: `items`
- `starry_night`: `place_label`, `star_word`
- `cover_title`: `title`, `artist`, `subtitle`, `tag`, `foot`, `art`
- `piano_stage`: `label`
- `rewind_clock`: `label`
- `love_letter`: `to_label`, `label`
- `graduation_day`: `banner`, `year_label`

## Campus-story pack (v4.0, 20 templates for "等你下课"-style school romance)

Each was authored for a single lyric and used exactly once per MV, so a 40-shot song never repeats a frame.

| type | shot | key extras |
|---|---|---|
| `alarm_clock_dawn` | rented room at 06:12, rumpled bed, window over the alley | `label` |
| `corner_encounter` | brick street corner, he looks up as she turns it | `label` |
| `exam_results` | scorer sheet on a desk, red pen circling his 468 | `label` |
| `campus_gate` | university gate at dusk, he stays outside | `gate_name` |
| `part_time_shop` | bubble-tea counter, he wears the apron | `menu` (3 strings) |
| `bento_kitchen` | pan with a finished omelette, bento box open, sticky note | `label` |
| `shoulder_pass` | backs turned, one near one far, motion streaks | `label` |
| `earphone_girl` | she walks past with earphones, notes drifting out | `label` |
| `classroom_window` | night façade, one window still lit, her silhouette inside | `label` |
| `classroom_dusk` | empty classroom, her bag open, jacket over the chair | `label` |
| `desk_lamp_letter` | lamp pool, letter half written, stack of envelopes | `label` |
| `calendar_flip` | wall calendar, year flips, one date circled in red | `years` (list) |
| `shadow_walk` | night street, he trails 20 metres behind | `label` |
| `letter_mailbox` | mailbox bank, his box open and empty, "收到了" note | `label` |
| `school_gate_wait` | gate bars, students spilling out, he checks his watch | `label` |
| `guitar_tree` | sitting under the tree, guitar across the lap, falling leaves | `label` |
| `crowd_search` | wall of backs, he rises on his toes, "?" overhead | `label` |
| `balloon_confession` | red balloons climbing, she turns back | `label` |
| `walk_away_far` | one-point street perspective, he shrinks into the vanishing point | `label` |
| `convenience_store` (existing, sign param) | 24h store at 03:40 | `store` text is now right-aligned so it never collides with the tag |

**Cover theme `school_bell`**: warm dusk, telephone wires, a paper plane, and a silhouetted school gate at the bottom with one figure waiting outside and one already through it — deliberately different from `night_city` / `piano_rain` / `sunset_film`.

**Transition**: `xfade_mode: "wipe"` is the default. Crossfading two scenes blends their corner labels into unreadable overlap; a wipe keeps a clean 1px seam and reads as a 16-bit screen push.

## Song-specific bespoke packs (one-off template per lyric line)

Later songs ship their own dedicated scene functions inside `scripts/pixel_rpg_engine.py` (never reused across songs):

- **说好不哭** (`shuohao_v2`, 39 shots / 39 unique templates; cover `darkroom_red` — red darkroom, hanging photos, film strip).
- **大笨钟** (`dbz_v1`, 49 shots / 49 unique templates; cover `bigben_dusk` — London dusk, Big Ben at cx=104, red double-decker, Thames reflection). Scene families: London landmarks (`bigben_*`, phone box, double-decker, Westminster bridge, Thames), story beats (`her_smug`, `stage_absent`, `treat_all`, `boombox`, `mini_court`, `run_dawn`, `hug_doorway`), and retro UI gags (VS screen, lie detector, RPG symptom panel, DVD menu, chat typing/deleting, dialogue choice box).
- **发如雪** (`faruxue_v1`, 69 shots / 69 unique templates, all `fr_*`; cover `moon_frost` — 2005 ancient-Chinese night, silver-blue frame, huge frost moon peeking top-right, plum branch bottom-left, wine cup, red lantern and snow roofs bottom-right). 古风 motifs + helpers at top of pack: `_fr_moon` / `_fr_wolfmoon` (crescent with fang teeth), `_fr_snow`, `_fr_mountains`, `_fr_pavilion`, `_fr_lantern`, `_fr_plum`, `_fr_stele`, `_fr_cup` / `_fr_pot`, `_fr_butterfly`, `_fr_butterfly` smoke/censer `_fr_incense` + `_fr_smoke`, `_fr_curtain`, `_fr_mirror`, `_fr_river`, `_fr_fire`, custom Hanfu sprites `_fr_man` (white hair option, sword, sage robe) and `_fr_woman` (white hair / wind / tears / mirror). Every lyric occurrence is its own scene: verse lines ×2 sets, chorus/reprise lines ×6 distinct stagings, 1-to-1 ending lines (lantern fair, flute duet, bronze mirror ×2, wine toast ×2, snowball chase, fireworks, butterfly outro, finale card). Recurring props never repeat the same composition: 发如雪 = hair streams (white hair close-ups, back view, snow steps, vortex, window, teardrop, snow blossoms), 焚香 = censer close-up / temple hall / smoke heart / phoenix / embers, 邀明月 = moon with dancer shade / terrace cup / giant moon toast / well / skiff / tower / pair at table.
- **暗号** (`anhao_v2`, 57 shots / 57 unique templates, all `an_*`; cover `pager_night` — 2002 flip-phone night, teal LCD reading 暗号, cassette lower-left, crescent moon and signal arcs). Motifs: flip phone, signal bars / bridges / Morse dot-dash, cassette decks and SIDE A→B flip, paper-cup hotline, red thread and pinky-promise, rooftop antennas and flashlights, rain-neon city. Story arc: tape insert → rooftop tuning → she knows his list → missed calls → wave code → pinky code → crowd guessing → static/weak signal → dark underpass → seaside/map → tear wiped → perfect world → Morse lanterns → cassette flip → …→ empty swing/offline phone → letting go → birdcage heart → ring box → radar lost → clock-compass → flashlight Morse → doorstep 302 → night-market run → shared umbrella → pinky forever → fireworks hug → dawn picnic → SMS “收到啦!” → kite 5/5 → coffee toast “叮” → CLEAR! finale. Reusable helpers live at the top of the pack (`_an_stars`, `_an_rain`, `_an_rings`, `_an_sig`, `_an_skyline`, `_an_phone`, `_an_cassette`, `_an_hand`, `_an_bubble`); each shot is still its own `_scene_an_*` function.

- **红尘客栈** (`hongchen_v1`, 52 shots / 52 unique templates, all `hc_*`; cover `inn_night` — 2012 ancient-Chinese dusk, vermilion/gold frame, string of red lanterns across the top, sand dunes with a camel silhouette, wine flag and 16-BIT footer). 古风武侠 motifs + helpers at top of packs (`output/hc_pack_a.py`…`g.py`): `_hc_lantern`, `_hc_lantern_string`, `_hc_roof`, `_hc_inn` (two-storey inn, uses `img_ref[0]` + `E_px_text_on` for the 客栈 sign), `_hc_flag`, `_hc_sand`, `_hc_dune`, `_hc_sword`, `_hc_paper`, `_hc_brush`, `_hc_willow`, `_hc_tea_set`, `_hc_umbrella`, `_hc_bamboo`, `_hc_cloudsea`, `_hc_moon_gate`, `_hc_plaque`, `_hc_fig_pair`, `_hc_horse`, `_hc_crane`, `_hc_pagoda`; reuses generic `_fr_stars/_fr_moon/_fr_mountains/_fr_plum/_fr_lantern/_fr_man/_fr_woman/_big_face/_chip`. Arc: intro 大漠风沙→封刀入鞘→客栈暮色→落笔“红尘”; verse 1 天涯风沙/红绳牵挂/东篱封刀/古刹鹤群/快马追兵/名利匾天平/江山王座卷轴/共华发玉簪; chorus 1 剑斩恩怨印/檐下相拥/暴风雨客栈/武林群雄/为你折腰/荒村野桥/远离尘嚣/柳絮执手; interlude 1 湖上小舟/倒茶/檐下红灯; verse 2 窗棂枝桠/对座饮茶/工笔画/提笔特写/灯下红颜/参禅/泪如梨花/写意山水卷; chorus 2 雨夜剑出鞘/楼台相拥/雨窗守候/比武场转身/跪系红带/雨后古道彩虹/云海日出/廊桥柳絮; interlude 2 牵马夕阳/竹林小径/孔明灯; bridge 山下武林灯火/梅下奉玉簪/回眸泪中带笑/酒旗收剑; outro 落日并辔/客栈灯火逐盏亮/梅下对饮/屋脊看星河流星/长卷收拢落印“完”/月满红尘渐隐黑.

- **彩虹** (`caihong_v1`, 47 shots / 47 unique templates, all `ch_*`; cover `rainbow_roof` — 2007 after-rain dusk, blue-and-gold panel, big rainbow over the city rooftop, wet tiles with rainbow puddles, guitar, cat and potted plant). 2007 校园/城市 melancholic motifs + helpers at top of packs (`output/ch_pack_a.py`…`e.py`): `_ch_stars`, `_ch_cloud`, `_ch_rain`, `_ch_splash`, `_ch_rainbow`, `_ch_city`, `_ch_puddle`, `_ch_guitar`, `_ch_polaroid`, `_ch_phone`, `_ch_mask`, `_ch_bottle`, `_ch_pill`, `_ch_heart_balloon`, `_ch_cat`, `_ch_umb`, `_ch_wave`, 2007 hoodie sprites `_ch_man` (`expr` normal/sad/smile, `wind`, `arm_up`) and `_ch_woman` (`hair_style` long/pony), close-up `_ch_bigface`. Arc: intro 雨窗/吉他/照片墙/雨后彩虹; verse 1 问虹/玻璃罐愿望/安静天空/云聚头顶/药房口罩/释怀纸条/时间解药/毒药瓶; chorus 1 失眠手机/玻璃相隔/太阳系/独行街/月台离别/依赖箱墙/玻璃罐的爱/天台床单; verse 2 空货架口罩/镜写释怀/沙漏日历/紫杯回忆; chorus 2 咖啡馆睡/末班公交/草原天幕/江畔长堤/出租车远去/门隔两房间/河边漂流瓶/清晨窗帘; final chorus 12 句全新舞台（电话亭/数羊/星座/机场航班/雨中纸条/沙漏/紫灯/车站/门后/玻璃罐/彩虹下明白）+ outro 雨后彩虹/街角重逢/落印「彩虹 · 完」. Audio sourced from B站 BV1HfsB6CE2i (263.51s m4a) because the supplied COS FLAC signature had expired; LRC timing from QQ songmid 004bRWFg3fej9y.

- **我不难过** (`bunanguo_v1`, 64 shots / 64 unique templates + cover 共 65 镜, all `bn_*`; cover `farewell_dusk` — 2003 暮紫粉黄昏, 她站在公寓楼下、他提着行李箱，路灯、湿地面水洼、雨丝、城市剪影). 2003 孙燕姿《未完成》都市秋冬 motifs + helpers in pack A (`output/bn_pack_a.py`): `_bn_stars`, `_bn_cloud`, `_bn_rain`, `_bn_city`, `_bn_lamp`, `_bn_moon`, `_bn_window`, `_bn_puddle`, `_bn_umbrella`, `_bn_cassette`, `_bn_photo` (couple/smile/sea/umbrella), `_bn_tear`, `_bn_case` (suitcase), long-coat sprites `_bn_man` (`expr` calm/sad/closed/smile, `arm` 0/1/2/3, `wind`), `_bn_woman` (`hair_style` long/bob, `expr` calm/sad/closed/tears/smile, `arm` 0/1/2), close-up `_bn_bigface`. Packs: A helpers+cover+前奏4 (302 门铃/窗边/磁带机/雨夜独行); B 主歌一5+副歌一前6; C 副歌一后7+间奏3 (车窗/霓虹/海边); D 主歌二8+副歌二7; E 桥段5+副歌三前7; F 副歌三收尾4+结尾段2+清晨尾声6 (城市日出/清晨房间/把旧时光收好/各自的方向斑马线/播放键弹起/落印「我不难过 · 完」). Every one of the 51 LRC lyric lines gets its own unique stage; repeated lines in verse 2 / chorus 2 / chorus 3 are restaged from scratch. Audio supplied by user (`Downloads/孙燕姿+-+我不难过.mp3`, 320.40s, 44.1kHz stereo) + matching `我不难过.lrc`; last lyric 283.0s, pure-music outro 290.0–320.40s split into 6 shots.
- **园游会** (`yuanhui_v1`, 63 shots / 63 unique templates, all `yh_*`; cover `funfair_dusk` — 2004 amber-dusk funfair, ferris wheel silhouette, candy bunting & balloons, mint grass, two small figures). 2004 七里香 sweet-campus motifs + helpers at top of pack A (`output/yh_pack_a.py`…`f.py`): `_yh_stars`, `_yh_cloud`, `_yh_sun`, `_yh_sunset`, `_yh_grass`, `_yh_bunting`, `_yh_bulbs`, `_yh_balloon`, `_yh_ticket`, `_yh_cotton`, `_yh_goldfish`, `_yh_eggcake`, `_yh_umbrella`, `_yh_ferris`, `_yh_booth`, `_yh_film`, `_yh_shadow`, `_yh_glass`, casual sprites `_yh_man` (`expr` smile/sad/blush, `arm_up`, `wind`) and `_yh_woman` (`hair_style` long/pony, `expr` smile/shy/flustered/closed) and close-up `_yh_bigface`. Arc: intro 园游会大门/摩天轮/气球棉花糖/入场券; verse 1 琥珀黄昏/素颜疯狂/影子拉长/入场券数羊/薄荷草地/牢记脸庞/琉璃清晨/喜欢被看穿; chorus 1 摊位艳阳/悄悄出现/慌乱模样/微笑欣赏/大太阳/撑伞/靠肩/深呼吸/捞鱼交谈/永不打烊/气球在手/牵手瞎逛/有话想讲/眼睛装忙/鸡蛋糕果酱/影片播放/一起逛; interlude 夜幕/夜市灯火/旋转木马; verse 2 all-new 窗内黄昏/疯狂爱心/清晨长影/看台数羊/薄荷花坛/侧脸剪影/琉璃露珠/夜色透明心; chorus 2 all-new 晨间摊位/递棉花糖/镜面慌乱/摩天轮车窗/白光正午/雨中蓝伞/观景台灯海/天台深呼吸/夜市霓虹捞鱼/深夜长椅/气球飘起/回廊牵手/天台夜话/套圈偷瞄/分食鸡蛋糕/放映机/黎明山丘; outro 回忆拍立得/摩天轮停转/门口重逢/牵手奔跑/烟花/落印「园游会 · 完」. Every one of the 50 lyric lines has its own unique stage; repeated lyric lines in verse/chorus 2 are restaged from scratch. Audio from B站 BV19sn86FEa1 (255.57s m4a, Hi-Res) because the supplied COS FLAC signature expired; LRC from QQ songmid 003nEQHr3Ceet5.

**Cover themes so far**: `night_city`, `piano_rain`, `sunset_film`, `school_bell`, `darkroom_red`, `bigben_dusk`, `pager_night`, `moon_frost`, `inn_night`, `rainbow_roof`, `funfair_dusk`, `farewell_dusk`.

**Rule of thumb**: lyric bar owns y=148–176 and the corner chip owns y≈4–22, so keep all scene action and text inside y≤146 and away from the top-left 90×22 chip zone.
