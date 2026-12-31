# Read Paper

[English](README.md) · **简体中文**

Read Paper 是一个陪你读科研论文的 [Agent Skill](https://agentskills.io/specification)。只需安装和调用 `$read-paper`。你给出问题、论文、图表或旧笔记，它会按任务选择随包安装的组件。

**假如这篇论文从未发表，只凭当时已有的证据，你会先做什么？** 即使已经读过论文，也可以试着重建研究思路。每一步设计都要从当时的问题和约束中找到依据。

## 一个入口，四个基础组件

| 内部组件 | 直接告诉 `$read-paper` | 阅读成果 |
| --- | --- | --- |
| [文献发现](.agents/skills/read-paper/components/discovery.md) | 曝光时间会不会导致表观运动加快？帮我选文献。 | 阅读顺序、每篇能回答的问题、数据复用和检索范围。 |
| [概述](.agents/skills/read-paper/components/overview.md) | 这几篇沿用同一模型，各自推进了什么？ | 先讲共同的物理图像，再给每篇一段笔记和一张论证图。 |
| [精读](.agents/skills/read-paper/components/close-reading.md) | 精读这两篇，重点讲标定，一次给我报告。 | 每篇都重建动机、检验证据、比较研究设计，再合并共同背景。 |
| [阅读成果整理](.agents/skills/read-paper/components/artifacts.md) | 补了这个对照以后，帮我修正原来的图。 | 更新图、笔记或一条结论，保留结果、出处和适用条件。 |

只给论文时默认概述。只问「标定以后图 2b 还检验了什么」，会直接解释这一处。精读时指定重点、篇数或交付格式，仍会完成每篇的完整论证。研究者档案按需复用这些组件，领域文献综述仍在规划中。详见[设计依据和跨领域实例](docs/reading-design.md)。

## 安装

本页对应 **dev/reading-v2** 开发分支。稳定版见 [main](https://github.com/StephM10/read-paper/tree/main)。常规阅读无需 Python，可选的本地概念和领域笔记功能需要 Python 3.9 或更高版本。

### 使用 [Skills CLI](https://github.com/vercel-labs/skills)

首次安装时在项目根目录执行以下命令，需要 Git 和 Node.js 22.20 或更高版本。若已有这条分支的本地副本，可直接在第二条命令中使用它的路径。将 `codex` 换成表中对应工具的 `-a` 参数值。保留 `-p` 只为当前项目安装，改成 `-g` 则为当前用户的所有项目安装。

```sh
git clone --branch dev/reading-v2 --single-branch --depth 1 https://github.com/StephM10/read-paper.git read-paper-dev
npx skills@1.13.0 add ./read-paper-dev --skill read-paper -a codex -p --copy
```

一次安装会复制完整的 `read-paper/`，包括四个内部组件。下表中的工具共用项目目录 `.agents/skills/`。最后一列是使用 `-g` 时 CLI 写入的个人目录。

| 工具与官方文档 | `-a` | 个人目录 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `~/.agents/skills/` |
| [Cursor](https://cursor.com/docs/context/skills) | `cursor` | `~/.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | `~/.agents/skills/` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `github-copilot` | `~/.agents/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `~/.agents/skills/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `antigravity` | `~/.gemini/config/skills/` |
| [Kimi Code CLI](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html) | `kimi-code-cli` | `~/.agents/skills/` |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `qwen-code` | `~/.agents/skills/` |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `openclaw` | `~/.openclaw/skills/` |
| [Windsurf / Devin Local](https://docs.devin.ai/desktop/devin-local/customizations) | `windsurf` | `~/.agents/skills/` |

### 无需 Node.js 的安装方式

[下载 ZIP](https://github.com/StephM10/read-paper/archive/refs/heads/dev/reading-v2.zip) 并解压。将 [read-paper 整个文件夹](.agents/skills/read-paper)复制到项目的 `.agents/skills/` 或上表中的个人目录。若看不到 `.agents`，请开启隐藏文件显示。保留 `components/`、`references/`、`agents/`、`scripts/` 和许可证。

- **[Cline](https://docs.cline.bot/customization/skills)** 的项目目录为 `.cline/skills/`，个人目录为 `~/.cline/skills/`。将文件夹复制到其中一个目录下，项目安装后的入口应为 `.cline/skills/read-paper/SKILL.md`。
- **Codex** 也可以直接在对话中执行以下安装请求。

```text
$skill-installer From StephM10/read-paper at ref dev/reading-v2, install the complete .agents/skills/read-paper directory.
```

本项目不提供 Claude Code 的安装支持。若聊天工具无法加载 Skill，可粘贴[独立提示词](System_Prompt.txt)并附上论文，使用精简流程。

**验证安装**　在项目中开启新会话，输入 `用 read-paper 说明概述和精读分别会给出什么。` 若工具找不到 Skill，请检查所选的安装目录下是否直接包含 `read-paper/SKILL.md`。

从旧开发版升级时，先备份自己的修改，把先前单独安装的 `literature-discovery`、`paper-overview`、`paper-close-reading`、`paper-reading-artifacts` 四个目录移出工具扫描的 Skill 目录，再更新 `read-paper` 并开启新会话。已有的本地笔记和路径配置可以继续使用。

## 试一试

提出科学问题，上传论文，提供标题、DOI、链接、节选，或直接说出研究者或课题组的名字。在工具中选中 `read-paper`，也可以在请求中点名它。Codex 支持输入 `$read-paper`。Skill 指令用英文编写，讲解使用你指定的语言，关键术语附英文对照，缩写在首次出现时给出全称。逐图解读需要能看到原图，文献和作者检索的范围取决于当前会话能访问的资料。

| 目标 | 示例请求 |
| --- | --- |
| 批量概述 | `每篇论文给我一段笔记和一张结构图。哪些结果可以直接比较？` |
| 练习研究设计 | `先讲清楚背景，让我来提出第一个实验。` |
| 看推理示范 | `从第一性原理出发，你会怎么做？先说你的方案，再讲作者的设计。` |
| 读懂一张图 | `从一条轨迹的原始坐标出发，带我算到图 2 的统计量，解释每一步的假设。` |
| 一次完成精读 | `读完整篇论文，覆盖每张图的所有分图，对比我们的设计和作者的路线。用西班牙语整理笔记。` |
| 快速认识一个组 | `我快要见这篇论文的通讯作者了，帮我了解一下这个组。` |
| 展开一个方向 | `详细讲讲染色质这条研究线。哪些预测得到了独立检验？` |
| 生成完整档案 | `一次给我完整的研究者档案，每个方向单独画图。` |

## 跨领域复习与积累

试着问「我们之前在哪篇论文里遇到过这个方法？带我回忆一下仪器实际测到了什么，这次哪一个假设变了？」旧论文可以提示需要核查的环节。讲解会在用到这个概念的地方简短复习，再根据新论文的证据判断结论。

默认在当前对话里积累笔记。要跨会话复习，可以告诉 `$read-paper` **在 Reading Knowledge 中启用本地概念笔记**，也可以在安装后的 `read-paper/` 目录执行一次以下命令。

```sh
python scripts/notes.py init
```

笔记目录默认为 `~/Reading Knowledge`。首次启用时使用空目录。可以把它作为 Obsidian 仓库打开，也可以直接阅读 Markdown 文件。如需仅在本机存储，请将该目录放在 Git 仓库和同步服务之外。工具在本地处理笔记，讲解时引用的片段会进入当前模型的上下文。

**换一个笔记目录。** Skill 读取本机可选配置文件 `~/.config/read-paper/notes-root.txt`，其中用一行填写目录的绝对路径，不加引号。启用标记保存在笔记目录中。迁移时先停止编辑，检查是否有未完成的写入，连同隐藏文件一起移动目录，再更新本机路径。在安装目录中运行 `python scripts/notes.py status`，并用 `read` 核对一篇已有笔记。个人配置文件仅保存在本机。

如果会话允许访问文件，Skill 会按概念名称、[别名](https://obsidian.md/help/aliases)和相同的原理寻找相关笔记，保存值得复用的讲解及来源。发现错误时会保留旧记录，追加带日期的更正，并用新情形检验这次纠错得出的阅读经验。修改共享 Skill 需要单独审阅。随时可以要求「这次只读笔记，不保存」或「这次跳过个人笔记」。无法访问本地文件时，也可以直接提供笔记参与讨论。

概念笔记（concept note）跟踪一个知识点在不同论文里的用法。领域笔记（field note）将这个领域的问题、机制、观测量和适用条件联系起来，例如 `Field - Microrheology`。遇到新证据时，只补充变化和来源。要指定长期侧重，可以说「记住我研究信号处理，适合时优先用它举例」。个人侧重保存在可选的 `Reading focus` 笔记中。每次跨领域类比都要检查新论文的假设。

[跨论文复习指南](.agents/skills/read-paper/references/learning.md)包含从显微成像迁移到系统性能评估的例子。[本地工具](.agents/skills/read-paper/scripts/notes.py)在追加前检查旧版本，若未完成的草稿阻止更新，请先比对草稿和原笔记再处理。

## 证据能支持多强的结论？

所有阅读任务都会判断证据对论文主张的支持程度。即使测量结果可靠，也可能有多个机制可以解释它。讲解会指出关键比较、证据能支持的最强结论，以及决定判断的测量条件或对照实验。

- **概述（overview）**　用短段落和结构图讲清楚每篇论文为何需要这项新工作、新方法怎样起作用、关键比较说明了什么。
- **精读（close reading）**　沿着测量、推导或模拟过程回到结果的来源，判断证据能区分哪些竞争解释。
- **研究者档案（researcher profile）**　追踪每个研究转折点的证据，辨认哪些工作共用了数据，哪些结果独立检验了课题组的解释。

## 一篇概述长什么样？

多篇论文依赖同一个模型或测量方法时，先用一个例子或一张示意图讲清共同基础。每篇的段落和结构图共同呈现论证。图中保留问题的由来、关键结果及其对应的分图编号，方便回查原文。最后再做跨论文比较。下面的观测和图号均为假设示例。

**跟踪误差（tracking error）会让粒子看起来呈现亚扩散（subdiffusion）吗？** 即使微球静止，两次定位的坐标也可能不同。假设各次定位误差（localization error）相互独立、均值为零、方差固定，且与粒子运动无关，那么在所有正时间间隔上，测得的均方位移（mean squared displacement，MSD）都会增加相同的常数。时间间隔越短，真实 MSD 越小，这个偏移量对双对数斜率的压低作用越明显。保持运动条件和曝光时间不变，降低定位精度后，短时间尺度的斜率进一步减小，说明测量误差可以造成这种现象。要判断校正后斜率是否仍然偏低，可以在相同成像条件下用固定微球估计偏移量，扣除后重新拟合。

```mermaid
flowchart TD
    Q["MSD 斜率偏低可能提示亚扩散<br/>跟踪误差能否造成同样的现象？"]
    Q --> T["保持运动条件和曝光时间不变<br/>改变定位精度"]
    T --> R["定位精度越低，短时间尺度的<br/>MSD 斜率越小（图 1b）"]
    R --> I["跟踪误差可造成亚扩散表象<br/>校正后的斜率仍未知"]
```

## 精读多做了什么？

1. **研究动机（motivation）**　回到当时的领域问题，找出前人工作留下的缺口。用图 A 记录自己的设计、不同解释各自的预测，以及什么结果会让你改变方案。
2. **证据（evidence）**　理论工作用数学推导连接模型与结论的物理图像。实验工作从样品一路追到图中的统计量。模拟工作分别检查模型、数值实现和可观测量（observable）。
3. **讨论（discussion）**　先根据结果组织自己的解释，再与论文的讨论比较。图 B 把作者的研究路线对应到具体分图和公式。
4. **方案比较（design comparison）**　对照两种设计能区分的解释、依赖的假设和实施条件。用对话中暴露的理解难点改进下一次讲解。

完整精读会保留解释物理图像和决定推断的公式，把必要的补充材料放在用到它的地方。你已经会用的知识可以一句话带过，新假设和关键推理会展开。关掉原文、补充材料和演示，报告本身仍能讲清论证。

笔记区分论文明确声称的内容、已核对的前人结论、基于证据的合理推断和仍待检验的猜测。完整流程见 [SKILL.md](.agents/skills/read-paper/SKILL.md)。

## 从第一性原理出发设计实验

假设一次扰动后，群体测量显示，两个基因组位点相互接触的细胞比例翻倍。在平稳的两态模型（stationary two-state model）下，若各细胞服从相同的动力学规律且抽样无偏，接触比例（contact fraction）等于平均接触时长除以完整接触与分离周期的平均时长。分离时间缩短和接触时间延长都能让这个比例翻倍。

| 平均接触时长 | 平均分离时长 | 接触比例 |
| ---: | ---: | ---: |
| 1 min | 9 min | 10% |
| 1 min | 4 min | 20% |
| 2.25 min | 9 min | 20% |

要区分表中后两种情形，需要分别测出接触和分离的持续时间，或取得另一项独立的动力学测量。由此可以先确定需要时间分辨观测（time-resolved observation），再选择具体仪器。

## 研究者与课题组档案

[两种档案](.agents/skills/read-paper/references/authors.md)都从研究者的科学思路（scientific thinking）出发。当时什么现象难以解释？哪条物理直觉提示了下一步该计算什么、测量什么？代表作展示研究者怎样沿这条思路推进，以及得到了什么结果。

默认的**精简版**约两分钟可读完。它梳理跨机构的学术经历，展开一个从问题到方法的推理实例，画出主要方向的树图，并推荐一篇先读的论文和一个见面时可以讨论的问题。后续可点名展开某个方向、追问细节或补充合作关系。

**完整版**一次给出学术经历时间线、研究方向树、各方向分图、关键转折的思路、合作关系、近期工作、讨论问题与阅读路径。代表作的数量由各方向的科学进展决定。

[一组文献，两个问题](docs/synthesis-pilot.md)用同一组虚构材料展示如何整理研究者的科学思路，以及如何在规划中的领域综述里比较竞争性解释。

## 增删内部组件与验证

在安装后的 [`read-paper/components/`](.agents/skills/read-paper/components) 中增删 Markdown 文件。每个文件用能说明任务的英文文件名，开头写明适用条件。例如添加 `uncertainty.md`，第一行写 `Use when the reader asks how uncertainty propagates.`，再写你希望采用的讲解方法。直接向 `$read-paper` 提问即可，无需注册或生成安装包。保留一个顶层 `SKILL.md`。移走某个组件会停用依赖它的工作，其他任务仍可使用。升级前请备份自定义内容。

在仓库根目录运行 `python -m unittest discover -s tests`，验证默认安装包和笔记工具。用[试读案例](tests/reading-cases.md)检查实际讲解。

## 致谢

[PaperForge](https://github.com/FeijiangHan/PaperForge) 启发了从已有知识重建研究思路的练习。它的[阅读流程](https://github.com/FeijiangHan/PaperForge/blob/main/.agents/skills/paper-reading/SKILL.md)也启发了反例分析和小规模复现。Read Paper 在此基础上加入多语言讲解、双图对照、针对理论、实验和模拟的证据分析，以及课题组研究脉络的梳理。

## 许可证

[MIT + NO CLAUDE（MITNC-1.0）](LICENSE) · [上游原文](https://github.com/the-shop/mitnc/blob/v1.1/versions/MITNC-1.0/LICENSE)

本项目采用源码可用（source-available）许可证。第 2 节规定排除授权的对象，第 2(c) 节说明独立用户选择工具的权利。复制或分发 Skill 时，请保留[随附的许可证](.agents/skills/read-paper/LICENSE)。
