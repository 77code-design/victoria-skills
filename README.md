# Victoria's Custom Skills & Material Library

Victoria 的个人仓库：存放为她专门建的 Muse skill，以及她的素材库的文字资产（提示词、台账、拆解文档与全量清单）。

- 仓库：`77code-design/victoria-skills`（Private）
- 首次导入：2026-12-03，2 个 skill + README
- 本次扩充：2026-12-03，README 扩写 + 素材库全部文字文件（29 个）

## 目录

- [1. 专门建的 Skill](#1-专门建的-skill)
  - [ai-video-director — AI 视频编导](ai-video-director/SKILL.md)
  - [material-library-workbench — 素材库工作台](material-library-workbench/SKILL.md)
- [2. 素材库](#2-素材库)
  - [提示词索引 VP001–VP013](material-library/04_提示词库/README.md)
  - [提示词机器可读全集 prompts.json](material-library/data/prompts.json)
  - [素材库总说明](material-library/README.md)
  - [全量清单（90 个媒体实测规格）](material-library/全量清单.csv)
  - [媒体原件与页面存档（Release）](https://github.com/77code-design/victoria-skills/releases/tag/material-library-v4)
- [3. 同步记录](#3-同步记录)

---

## 1. 专门建的 Skill

为 Victoria 专门建的，共 2 个。

### 1. ai-video-director — AI 视频编导

完整的编导 skill，不是单一的拆解/镜头技巧。

- **职责全貌**：定调与观众钩子、叙事结构、表演导演、场面调度、节奏剪辑、声音、美术统筹、制片路线、主动补位
- **看家强项**：对场景、环境、灯光、人物、镜头的实测级把握
  - 四层逐帧拆解：场景/环境、灯光、人物、镜头（景别用脸宽占比实测，不靠"近景"猜）
  - 首帧锚定构图：构图靠首帧定妆图，提示词喊"拉远"基本无效（实测只动约 2 个百分点）
  - 动态质检：幅度 = 位置 × 速度 × 运动模糊，只验静帧位置算漏检
  - 卡点图谱先行、原 BGM 保全
- **开场库**：好莱坞 / 意外 / 倒叙 / 变装 / POV
- **生成器定式对策**：托腮定式、结尾回落平静、文字标签错位、领口滑一字肩、续生脸漂（双图锁脸）
- 文件：
  - [ai-video-director/SKILL.md](ai-video-director/SKILL.md) — 主文件
  - [ai-video-director/skill.yaml](ai-video-director/skill.yaml) — 元信息
  - [ai-video-director/references/手法库.md](ai-video-director/references/手法库.md) — 十二类手法（运镜/开场/景别/机位等），每条带提示词片段和风险备注

### 2. material-library-workbench — 素材库工作台

把散落的图片、视频、提示词和文档整理成可浏览的素材库工作台。

- **方法**：先盘点实测规格（ffprobe / PIL，跳过隐藏缩略图目录）再建索引，默认只建索引不动原文件
- **结构**：8 分区分类（按工作类型）、提示词模块库、成片台账（状态 + 底版规则）、可浏览页面
- 文件：
  - [material-library-workbench/SKILL.md](material-library-workbench/SKILL.md) — 主文件
  - [material-library-workbench/skill.yaml](material-library-workbench/skill.yaml) — 元信息
  - [material-library-workbench/scripts/inventory.py](material-library-workbench/scripts/inventory.py) — 盘点脚本

### 怎么取回使用

把 `ai-video-director/` 和 `material-library-workbench/` 两个文件夹原样放回 `~/workspace/custom-skills/` 下，即可被 Muse 检索和触发。

[回到目录](#目录)

---

## 2. 素材库

文字在仓库正文，媒体原件在 Release（见本节末尾）。

素材库 v4（2026-12-03）：共 90 个媒体文件（视频 62 / 图片 28），07 声音另有 10 条独立音频，04 提示词库现为 13 个模块（含编导手法库）。

`material-library/` 下按原分区同步了全部 29 个文字文件：

| 分区 | 内容 | 文字文件 |
|---|---|---|
| [01_角色档案](material-library/01_角色档案/README.md) | 角色 A/B/C 档案说明 | README |
| [02_服装单品](material-library/02_服装单品/README.md) | 服装单品说明 | README |
| [03_场景](material-library/03_场景/README.md) | 场景说明 | README |
| [04_提示词库](material-library/04_提示词库/README.md) | 人物锁定、妆容、穿搭、发型、场景、编导手法库等模块 | 索引 + 13 个模块 |
| [05_参考原片](material-library/05_参考原片/README.md) | 参考原片说明 | README |
| [06_成片](material-library/06_成片/README.md) | 成片台账（状态、底版关系） | README + BRIDGE_PLAN |
| [07_声音](material-library/07_声音/README.md) | 音频与混音说明 | README |
| [08_文档](material-library/08_文档/README.md) | 抖音重制 / 重制2 拆解报告、卡点图谱、细化拆解与提示词 | README + 4 份文档 |
| 根目录 | 素材库总说明、全量清单、搬移记录 | [总说明](material-library/README.md) + [全量清单](material-library/全量清单.csv) + [搬移记录](material-library/搬移记录.csv) |

[全量清单.csv](material-library/全量清单.csv) 是全部 90 个媒体的实测清单（规格以 ffprobe / 图片实测为准），据此可以定位每一个媒体文件。

**提示词索引（2026-12-03 按 apimodels/muse-video-prompts 的整理方法重编）**：04 的 13 个模块已编 VP001–VP013，每份加了统一头信息（分类 / 状态 / 来源 / 搭配 / 已知坑），正文未改；索引页在 [04_提示词库/README.md](material-library/04_提示词库/README.md)（分类表 + 「这些提示词是怎么写的」），机器可读全集在 [data/prompts.json](material-library/data/prompts.json)。

### 媒体原件在哪里：Release `material-library-v4`

- 媒体共 100 个文件、约 259 MB（视频 62 个约 237 MB、图片 28 个约 15 MB、音频 10 个约 6 MB）。仓库正文只放文字（连接器只能推 UTF-8 文字，二进制会被拒绝），媒体原件打包放在本仓库的 Release 里，仓库保持轻量
- Release 地址：https://github.com/77code-design/victoria-skills/releases/tag/material-library-v4 ，共 25 个附件、合计 304 MB，已逐个按字节数回读核对
  - 01 / 02 / 05 / 07 各 1 包；06 成片 75 个文件分 17 个小包（`material-06-films-p01.zip` 至 `p17.zip`，每包约 14 MB — 网页上传通道传不动约 80 MB 的大包，故拆小）
  - 素材库浏览页面导出版（单文件 64 MB，压缩后 45 MB）拆成 4 个分卷 `material-library-page.zip.part-aa` 至 `part-ad`：全部下载到同一文件夹，7-Zip 打开 part-aa 即可解压；导出版有少数动态资源未内嵌，以 Muse 里的原页面为准

[回到目录](#目录)

---

## 3. 同步记录

| 日期 | 内容 | 提交 |
|---|---|---|
| 2026-12-03 | 首次导入：2 个 skill（6 个文件）+ README | f9d7616 |
| 2026-12-03 | README 扩写 + 素材库 29 个文字文件 | 96f3408 |
| 2026-12-03 | 媒体原件 100 个 + 页面导出版打包发布到 Release `material-library-v4`（25 个附件） | Release |
| 2026-12-03 | README 同步 Release 说明 | a65257f |
| 2026-12-03 | 提示词重编：VP001–VP013 编号 + 统一头信息 + 04 索引页 + data/prompts.json | a4a7673 |
| 2026-12-03 | 根 README 加可点击目录（锚点 + 文件链接），分区表与文件引用全部改成链接 | 本次提交 |
