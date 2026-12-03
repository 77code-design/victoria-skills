# 07 声音

目前**没有独立音频文件**入库：所有成片的音轨都封在视频里（全量清单.csv 里标了每支有无音轨）。
已知的声音资产/状态：
- 海滩版 `beach-coldwhite-bright-5s.mp4`：**无音轨**，注意别当有声版用
- 车内版配音草稿：原声0.8音量 + 英文女声配音（0.75s「等一下，别动。」/ 6.2s「好啦。」），偏播音腔、不是轻声 intimate 效果，仅草稿，未定版
- 待翻拍计划里的 BGM 需求：原片同风格、同 BPM/卡点重做（等原片入库后在此登记 BPM 和卡点表）
以后生成的 BGM、配音单独放这里登记：文件名 + BPM + 用在哪支成片。

## 2026-12-03 更新（已有独立音频文件入库）
- `bgm129.wav` — 抖音重制原创 129 BPM 卡点轨（鼓点+贝斯纯器乐，无旋律线），用在 `06_成片/视频/remake-douyin-final.mp4`（源：remake-douyin/bgm129.wav，复制入库）
- ONE HIT 英文 VO（源：onehit-edit/，复制入库）：`vo1-onehit.mp3`（开场 "One hit."）、`vo2-blacksuit.mp3`、`vo3-redleather.mp3`、`vo4-silver.mp3`、`vo5-sport.mp3`、`vo6-sport-short.mp3`（运动版短句）、`vo7-blackedge.mp3`（LOOK 05 用）；混音说明：定稿链路为固定增益（音乐 0.7、VO 总线 1.35）+ alimiter，不用 loudnorm 单遍、不用 sidechain（会埋首尾 VO）。

## 2026-12-03 更新（抖音重制2）
- `bgm_original.wav` — 抖音重制2原 BGM 原轨（48kHz 立体声，源：remake-douyin2/bgm_original.wav，从原片提取；表演段 0–10.3s，约 135 BPM；用在 `06_成片/视频/remake-douyin2-final-orig.mp4`，卡点零损失）
- `bgm135.wav` — 抖音重制2原创同图谱卡点轨（135 BPM，10.67s，鼓点+贝斯纯器乐，无旋律线；0.3s 偏移使小节重音对上 3.86s；用在 `06_成片/视频/remake-douyin2-final-new.mp4`；卡点图谱见 08_文档/抖音重制2-卡点图谱.md）
