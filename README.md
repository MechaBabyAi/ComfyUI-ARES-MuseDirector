# ComfyUI-ARES-MuseDirector

> **ARES MuseDirector** — 用于音乐生成工作流的 ComfyUI 提示词构建节点。  
> 通过下拉菜单组合风格、声纹、节奏、氛围与情绪等参数，输出**主提示词**与**负面提示词**（双端口），适配 ACE-Step、Suno 风格等以自然语言为条件的音乐生成模型。

> **Unofficial / Third-party tool — 本项目为非官方第三方工具。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![ComfyUI](https://img.shields.io/badge/ComfyUI-Node-blue.svg)](https://github.com/comfyanonymous/ComfyUI)

---

## 特性一览

| 能力 | 说明 |
|------|------|
| **双输出** | `提示词` + `负面提示词`（质量底线 + 与当前情绪对立的「不想要」元素），下游若支持 negative 可直接接入。 |
| **情绪英文化** | 40 种中文情绪 UI，写入模型的是对应**英文情绪描述**，便于英文语料模型理解。 |
| **输出格式** | `多行带标签` / `单行紧凑` / `纯描述无标签` 三选一。 |
| **随机灵感** | 一键随机风格、语言、声纹/人声、情绪、节奏、氛围及部分布尔开关，适合快速试错。 |
| **叙事模式** | `保留中文叙事`：在 `[Context: …]` 中保留中文主题与剧情；关闭则改为**英文抽象语境**，避免中文长叙事直接进入英文模型。 |
| **自定义补充** | 可选多行字符串，追加在主提示词末尾（如指定乐器、段落结构等）。 |
| **风格 × 42** | 中文流行、City Pop、Synth-pop、Neo-Soul、EDM、Lo-fi、古风、史诗、深夜电台等。 |
| **声纹预设 × 50** | 抽象声线类型，**不绑定任何真实歌手**。 |
| **氛围 × 25 / 节奏 × 10** | 场景氛围与 BPM 区间或描述性节奏。 |
| **多语言演唱** | 中 / 英 / 日 / 韩及三种双语混合。 |
| **Tooltips** | 各输入项均带悬停说明（ComfyUI 支持 `tooltip` 的版本下可见）。 |

---

## 安装

将本仓库整体放入 ComfyUI 的自定义节点目录，例如：

`ComfyUI/custom_nodes/ComfyUI-ARES-MuseDirector/`

然后**重启 ComfyUI**。  
本项目**无第三方 Python 依赖**（仅标准库 `random`），`requirements.txt` 中已注明。

> 已不再使用 `pyproject.toml`；若你本地仍有旧文件可手动删除。

---

## 用法

1. 右键添加节点 → 分类 **`ARES/MuseDirector`** → **`ARES MuseDirector 音乐导演`**。  
2. 将 **`提示词`** 接至音乐生成节点；若下游支持负面提示，将 **`负面提示词`** 一并接入。  
3. 主要输入说明：

| 输入 | 说明 |
|------|------|
| 歌曲风格 / 歌曲语言 | 编曲基调与演唱语言标签（英文写入主提示词）。 |
| 声纹预设 | 抽象声线；选「无」时使用「人声类型」。 |
| 歌曲情绪 | 中文下拉，对应英文写入 `[Emotion: …]`。 |
| 输出格式 | 多行标签 / 单行紧凑 / 纯英文描述串。 |
| 随机灵感 | 开启后每次执行随机组合上述下拉项及部分布尔项（不自动改写「歌曲主题」「简单剧情」文本框）。 |
| 保留中文叙事 | 控制 `[Context: …]` 是否包含中文主题与剧情。 |
| 歌曲主题 / 简单剧情 | 叙事文本；关闭「保留中文叙事」时 Context 为英文抽象说明。 |
| 歌曲节奏 / 氛围关键词 | 英文节奏与氛围段落。 |
| 强调副歌 / 商业感 / 真实人声 | 写入 `[Production: …]` 的可选片段。 |
| 自定义补充（可选） | 追加在主提示词末尾。 |

### 主提示词示例（多行带标签）

```text
[Style: modern Mandarin C-pop, emotional pop arrangement, clean commercial production, uplifting melodic structure]
[Vocal Style: rich emotional baritone, warm storytelling male vocal, textured resonance, soulful grounded delivery, strong dynamic control]
[Language: Mandarin Chinese vocal, natural pronunciation]
[Tempo: slow tempo ballad, 60-80 BPM, emotional breathing space, deliberate pacing]
[Emotion: healing soothing comfort, gentle reassurance, emotional restoration]
[Context: 城市夜晚的爱情 - 两个人在城市中慢慢走散]
[Atmosphere: city nightscape, urban glow, metropolitan vibe]
[Production: dynamic chorus lift, emotional climax, commercial production, professional mastering, realistic human vocal texture, studio quality]
[Final: high fidelity, detailed modern arrangement]
```

### 负面提示词

由固定「低质量 / 失真 / 相位问题」等底线项，加上与**当前所选情绪**对立的幽默化反例短语拼接而成，用于在支持 negative 的模型上收窄结果。可按需在后续节点中再拼接你自己的排除词。

---

## 兼容性说明

- **ComfyUI**：近期版本；需支持节点输入字典中的 `tooltip`（较旧版本会忽略未知字段，不影响运行）。  
- **Python**：3.10+。  
- **工作流升级**：本节点现返回 **两个** `STRING`；旧工作流若只接了一个输出口，需补接或忽略第二输出。  
- **节点 ID**：`ARES_MuseDirector` 为主 ID，`ARES_ACE_Step_Music_Director` 仍为别名类映射，旧图可加载；端口名 **`歌星选择`** 已改为 **`声纹预设`**，旧连接需重连。

---

## 免责声明

1. 本项目为**非官方第三方**工具，与 ACE-Step、Suno、StepFun、ACE Studio 及任何具体音乐模型/服务**无关联、无背书**；名称仅表示适配范围。  
2. 仅生成文本提示词，**不包含、不分发**任何受版权保护的录音、乐谱或歌词。  
3. 「声纹预设」为通用声学描述，**不指向任何自然人**。请勿在自定义文本中写入真实艺人姓名或意图模仿特定声音/作品的指令；禁止用于「AI 翻唱 / 复刻艺人」等侵权用途。  
4. 使用者对生成与传播内容**自行承担法律责任**。  
5. 仅供学习、研究及个人非侵权创作。

---

## 协议

MIT License，见 [LICENSE](./LICENSE)。

## 致谢

- [ComfyUI](https://github.com/comfyanonymous/ComfyUI)  
- [ACE-Step](https://github.com/ace-step/ACE-Step)（开源音乐生成参考实现）
