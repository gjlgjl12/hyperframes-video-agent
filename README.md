# 教学微视频合集（HyperFrames + 阿里云百炼）

用「先实测 TTS 音频定时长 → 再写 HTML 合成 → HyperFrames 逐帧渲染」的流程制作的 16:9 教学微视频，
全部为 1920×1080 / 30fps / H.264 + AAC，旁白由百炼 `qwen3-tts-flash`（Ethan 音色）合成，BGM 由纯 Python 脚本生成。

## 成片

| 作品 | 时长 | 规格 | 文件 |
|---|---|---|---|
| 《动量守恒》高中物理知识科普 | 60.0s / 8 镜 | 1080p30 · delivery 画质 | `renders/动量守恒-高中物理.mp4` |
| 《TTS 和双工语音的区别》教学微课 | 18.0s / 4 镜 | 1080p30 · delivery 画质 | `renders/TTS和双工语音的区别.mp4` |

## 目录结构

```
index.html                 当前合成：《动量守恒》8 镜分镜（SVG 图形 + GSAP 时间线 + 字幕 + 音轨）
assets/audio/              逐句旁白（mom_*.wav / line_*.wav）与合成 BGM
assets/js/gsap.min.js      本地 GSAP 动画库
scripts/gen_bgm_momentum.py   纯 Python 合成 60s 氛围 BGM（Pad + 钟琴）
scripts/gen_bgm_micro.py      纯 Python 合成 18s 氛围 BGM
renders/                   成片 MP4 与抽帧预览图
验收报告-动量守恒.md        《动量守恒》时间轴、实测时长与验收记录
验收报告.md                《TTS 和双工语音的区别》验收记录
```

## 时间轴（《动量守恒》）

| 镜 | 起始 | 时长 | 内容 |
|---|---|---|---|
| 01 | 0.0 | 7.6 | 两车相撞：动量概念引入 |
| 02 | 7.6 | 7.6 | p = mv，矢量与方向 |
| 03 | 15.2 | 7.8 | 合外力为零 → 总动量不变 |
| 04 | 23.0 | 6.4 | 初动量矢量和 = 末动量矢量和 |
| 05 | 29.4 | 7.6 | 碰撞粘连 / 爆炸分裂，动量仍守恒 |
| 06 | 37.0 | 7.8 | 时间极短、内力远大于外力 → 近似守恒 |
| 07 | 44.8 | 7.4 | 只抓初末态，中间过程忽略 |
| 08 | 52.2 | 7.8 | 总结：动量守恒定律 |

## 本地复现

1. 复制 `.env.example` 为 `.env`，填入 `DASHSCOPE_API_KEY`（阿里云百炼）
2. 安装依赖：`npm install hyperframes`
3. 生成 BGM：`python scripts/gen_bgm_momentum.py`
4. 校验合成规范：`npx hyperframes check --json`
5. 渲染成片：`npx hyperframes render -q delivery --output renders/动量守恒-高中物理.mp4`

Windows 下渲染若需指定本地 ffmpeg / Chrome，可用环境变量：
`HYPERFRAMES_FFMPEG_PATH`、`HYPERFRAMES_FFPROBE_PATH`、`PUPPETEER_EXECUTABLE_PATH`。

> `.env` 含密钥，已被 `.gitignore` 排除，不会进入仓库。
