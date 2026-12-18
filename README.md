# pixel-rpg-mv-skill

Pure-code 16-bit Pixel RPG storytelling music-video generator as an Agent Skill. Every frame is drawn in code (`320×180` integer-scaled `4×` to `1280×720 @ 24fps`), then encoded to MP4 with your own audio. No video-generation API, no hand-drawn frames.

这是我在用的增强版，已为《暗号》《发如雪》《红尘客栈》《彩虹》《园游会》《我不难过》等歌曲注入过逐句专属场景（共 441 个场景模板 + 11 个封面主题，其中 288 个为歌曲专属场景）。

## 安装

把这个仓库的整个目录放到 Agent Skills 目录即可，例如：

- WorkBuddy：`~/.workbuddy/skills/pixel-rpg-mv/`（仓库根目录即 skill 目录，含 `SKILL.md`）
- 其他兼容 Agent Skills 格式的工具：`.agents/skills/pixel-rpg-mv/`

依赖：

```bash
pip install -r requirements.txt   # numpy, scipy, Pillow
```

渲染还需要 ffmpeg（用于 H.264/AAC 编码与音频解码）。

## 用法

准备好 `storyboard.json`（格式见 `references/scene_templates.md` 和 `examples/`），然后：

```bash
python scripts/render_pixel_mv.py \
  --config path/to/storyboard.json \
  --output output/my_song_pixel_rpg.mp4 \
  --audio path/to/song.mp3 \
  --contact-sheet output/contact_sheet.jpg \
  --gif output/preview.gif

python scripts/qa_verify.py output/my_song_pixel_rpg.mp4
```

`--audio` 省略时使用内置免版权的 8-bit 演示配乐。分镜的 `speaker` 字段用 `"他"` / `"她"` / `"合"` 指定字幕左侧的细色条与进度条颜色（不显示文字标签）。

## 目录

- `SKILL.md` — skill 说明与制作流程
- `scripts/pixel_rpg_engine.py` — 场景引擎（全部场景模板、像素中文字、封面、歌词条）
- `scripts/pixel_mv_audio.py` — 内置 8-bit 配乐合成 / 外部音频接入
- `scripts/render_pixel_mv.py` — 分镜渲染 CLI（MP4 + contact sheet + GIF）
- `scripts/qa_verify.py` — 成片校验（分辨率、编码、音轨）
- `references/scene_templates.md` — 全部场景模板、参数与分镜格式
- `examples/` — 可直接参考的 `storyboard.json` 样例

## 来源

原技能仓库：[10291124jcjc-dotcom/pixel-rpg-mv-skill](https://github.com/10291124jcjc-dotcom/pixel-rpg-mv-skill)（`pixel-rpg-mv`）。本仓库是在其基础上持续扩展的版本：新增逐句专属场景包、封面主题、歌词字幕优化等。
