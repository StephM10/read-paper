# Read Paper

**English** · [简体中文](README.zh-CN.md)

Read Paper is one [Agent Skill](https://agentskills.io/specification) for scientific reading. Install and invoke `$read-paper`. Give it a question, paper, figure or old note. It chooses the relevant parts of the bundled workflow.

**If this paper had never appeared, what would the evidence available at the time have led you to try?** You can use the exercise with a paper you already know. Each design choice needs a justification that stands on its own.

## One skill with four built-in components

| Internal component | Ask `$read-paper` | What you get |
| --- | --- | --- |
| [Discovery](.agents/skills/read-paper/components/discovery.md) | Could exposure time explain the apparent increase in motion? Find studies worth reading. | A reading path, what to check, which sources share data and where the search stopped. |
| [Overview](.agents/skills/read-paper/components/overview.md) | These papers share a model. What did each one add? | The shared physical picture, then a short paragraph and argument map for each paper. |
| [Close reading](.agents/skills/read-paper/components/close-reading.md) | Read both papers in depth, focusing on calibration. Write one report. | A full reconstruction of the question, evidence and designs for each paper, with shared background taught once. |
| [Notes and maps](.agents/skills/read-paper/components/artifacts.md) | Revise this diagram after the new control. | An updated map, note or finding with its evidence location and the limits of the conclusion. |

A paper alone gets an overview. Asking only “What did Fig. 2b test after calibration?” gets a focused answer. A full reading keeps its depth when you specify a focus, a batch or an output format. Researcher profiles reuse these components. Field-wide literature review remains a design goal. See [design sources and a worked example](docs/reading-design.md).

## Install

This page tracks the **dev/reading-v2** branch. For the stable version, see [main](https://github.com/StephM10/read-paper/tree/main). The reading modes work without Python. Optional local concept and field notes use Python 3.9+.

### With the [Skills CLI](https://github.com/vercel-labs/skills)

For a fresh install, run these commands from the project root with Git and Node.js 22.20 or later. If you already have a checkout of this branch, use its path in the second command. Replace `codex` with the `-a` value for your tool. Use `-p` for this project or replace it with `-g` for all your projects.

```sh
git clone --branch dev/reading-v2 --single-branch --depth 1 https://github.com/StephM10/read-paper.git read-paper-dev
npx skills@1.13.0 add ./read-paper-dev --skill read-paper -a codex -p --copy
```

This installs the entire `read-paper/` folder, including all four components. The tools below share `.agents/skills/` at the project level. The last column shows where the CLI installs personal skills with `-g`.

| Tool and documentation | `-a` | Personal directory |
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

### Without Node.js

[Download the ZIP](https://github.com/StephM10/read-paper/archive/refs/heads/dev/reading-v2.zip) and extract it. Copy the entire [read-paper folder](.agents/skills/read-paper) into your project’s `.agents/skills/` or a personal directory above. If `.agents` is hidden, enable hidden files in your file manager. Keep `components/`, `references/`, `agents/`, `scripts/` and the license together.

- **[Cline](https://docs.cline.bot/customization/skills)** uses `.cline/skills/` for the project or `~/.cline/skills/` for personal use. For a project installation, the resulting file is `.cline/skills/read-paper/SKILL.md`.
- **Codex** also accepts this request in chat.

```text
$skill-installer From StephM10/read-paper at ref dev/reading-v2, install the complete .agents/skills/read-paper directory.
```

Claude Code is outside the supported installation targets. For a chat without skill discovery, paste the [standalone prompt](System_Prompt.txt) and attach the paper. It covers the reading tasks in a shorter form.

**Check the installation.** Start a new session in the project and ask `Use read-paper to explain how an overview differs from a close reading.` If the skill is missing, check that `read-paper/SKILL.md` sits directly under the chosen skills directory.

Upgrading an older development install? Back up local edits. Move the separately installed `literature-discovery`, `paper-overview`, `paper-close-reading` and `paper-reading-artifacts` folders outside the directories your tool scans for skills. Update `read-paper` and start a new session. Your local note store and path settings carry over.

## Try it

Ask a research question, attach a paper, provide a title, DOI, URL or excerpt, or name a researcher or lab. Select `read-paper` in your tool or mention it in the request. In Codex you can type `$read-paper`. The instructions are in English. The skill replies in your preferred language, gives English equivalents for key terms and expands abbreviations on first use. Figure-level reading requires access to the figures. Literature and author searches depend on the sources available in your session.

| Goal | Example request |
| --- | --- |
| Survey a batch | `Give me a paragraph and an argument map for each paper. Which results are comparable?` |
| Practice research design | `Teach me the background and let me propose the first experiment.` |
| See a worked solution | `What would you try from first principles? Show me before explaining the published design.` |
| Work through the evidence | `Follow one trajectory from the raw positions to the statistic in Figure 2. Explain each assumption.` |
| Finish in one pass | `Read the full paper, cover all figure panels, and compare our design with the authors' route. Write the notes in Spanish.` |
| Get a brief profile | `Introduce the corresponding author's lab before I meet them.` |
| Expand a branch | `Show me the chromatin branch in more detail. Which predictions were tested independently?` |
| Get a full profile | `Give me the full researcher profile in one pass, including a map for each direction.` |

## Build knowledge across fields

Try *We used this method before. Remind me what the instrument actually measures and which assumption changes here.* An earlier paper can suggest a check. Each new result still needs its own evidence. The skill presents the connection where it helps the explanation.

By default, notes stay in the conversation. To enable local learning, ask `$read-paper` to **enable local concept notes in Reading Knowledge**. Alternatively, run the following once from the installed `read-paper/` directory.

```sh
python scripts/notes.py init
```

The default folder is `~/Reading Knowledge`. Open it as an Obsidian vault or browse the Markdown files directly. Use an empty folder on first setup. Keep it outside repositories and sync services if you want local-only storage. The helper works locally. Excerpts used in a lesson enter the active agent's context.

**Choosing another folder.** The skill reads one optional local file, `~/.config/read-paper/notes-root.txt`. Put the absolute folder path on one line, without quotes. The note store needs its own opt-in marker. To relocate it, stop edits, check for unfinished writes, move the entire folder including hidden files, and update the local path. Run `python scripts/notes.py status` from an installed skill and confirm a known note with `read`. Keep the path file private.

With file access, the skill looks up relevant concepts by name, [alias](https://obsidian.md/help/aliases) or underlying idea. It saves useful explanations and sources, appends dated corrections and tests the lesson of a correction against a new case. It leaves shared skill changes for separate review. Ask *Use my notes without saving* or *Skip personal notes for this reading* at any time. A chat without file access can still use notes you provide.

A concept note follows one idea between papers. A field note such as `Field - Microrheology` links the field's questions, mechanisms, measurements and limits. When a new paper changes the picture, the skill adds the change and its source. To set a local preference, ask *Remember that I study signal processing. Use it to motivate examples when relevant.* An optional `Reading focus` note records explicit choices. The skill checks each analogy against the new paper.

See [Learning across papers](.agents/skills/read-paper/references/learning.md) for an example across microscopy and system performance. The [local helper](.agents/skills/read-paper/scripts/notes.py) checks the previous revision before adding an entry. If a pending draft blocks an update, compare it with the note before resolving it.

## How strong is the evidence?

All reading tasks evaluate the support for individual claims. A reliable measurement can leave the mechanism open. The lesson identifies the comparison that matters, the strongest conclusion it supports and the method or control that sets the limit.

- **Overview.** A short paragraph and map show why each advance was needed, how it works and what the decisive comparison establishes.
- **Close reading.** Trace the measurement, derivation or simulation behind the result. Check which alternative the evidence can distinguish.
- **Research program.** Follow the evidence behind each turning point. Identify shared data and independent tests of the group's interpretation.

## What an overview looks like

When several papers use the same model or measurement, the overview first explains how it works through one concrete example or sketch. The paragraph and map together explain each paper's argument. The map shows what prompted the question and how the evidence answers it. Panel labels help the reader locate the decisive results. A batch ends with a comparison across papers. The observations and panel labels below are hypothetical.

**Can tracking error mimic subdiffusion?** Even a stationary bead appears to move when two measurements of its position differ. For independent, zero-mean localization errors of fixed variance unrelated to motion, the mean squared displacement (MSD) gains the same offset at every positive lag. The offset flattens the log–log slope most at short lags, where the true MSD is small. At fixed dynamics and exposure time, poorer localization precision produces a shallower short-lag slope, implicating measurement error. To check whether the shallow slope persists, estimate the offset with immobilized beads under matched imaging conditions and subtract it before fitting again.

```mermaid
flowchart TD
    Q["A shallow slope can suggest subdiffusion.<br/>Could tracking error mimic it?"]
    Q --> T["Vary tracking precision at fixed dynamics and exposure"]
    T --> R["Poorer precision gives a shallower short-lag slope<br/>of the mean squared displacement (Fig. 1b)"]
    R --> I["Tracking error can mimic subdiffusion.<br/>The slope after correction remains unknown."]
```

## What a close reading adds

1. **Motivation.** Reconstruct the field's question and the gap left by prior work. Record a proposed design, competing predictions and a reason to change course in Map A.
2. **Evidence.** Connect the physical model to the result through a derivation. For experiments, trace the measurement from the sample to the plotted statistic. For simulations, check the model, numerical implementation and observable separately.
3. **Discussion.** Sketch an interpretation from the results before comparing it with the published discussion. Map B ties the paper's route to specific panels and equations.
4. **Comparison.** Judge the two designs on what they could distinguish, their assumptions and their feasibility. Use difficulties from the dialogue to improve the next lesson.

Each full reading includes the equations that express the physical picture or support a decisive inference. Essential material from supplements appears where it is needed. A familiar idea may take a sentence. A new assumption or difficult inference gets room. The report should teach the argument even with the paper, supplements and demos closed.

The notes distinguish reported claims, independently checked literature, inferences and open hypotheses. The full workflow starts in [SKILL.md](.agents/skills/read-paper/SKILL.md).

## A first-principles design example

Suppose a population assay reports that the fraction of cells with two loci in contact doubles after a perturbation. Under a stationary two-state model with equivalent cells and unbiased sampling, this fraction equals the mean contact duration divided by the mean duration of a full contact–separation cycle. Shorter separations and longer contacts can produce the same observation.

| Mean time in contact | Mean time apart | Contact fraction |
| ---: | ---: | ---: |
| 1 min | 9 min | 10% |
| 1 min | 4 min | 20% |
| 2.25 min | 9 min | 20% |

To tell the two hypothetical changes apart, we need the durations of contact and separation, or another independent kinetic measurement. This motivates a time-resolved observation before we choose a particular instrument.

## Researcher and lab profiles

Both [profile formats](.agents/skills/read-paper/references/authors.md) trace how a researcher approaches a problem. What was hard to explain at the time? Which physical insight suggested what to calculate or measure? The representative papers show how the researchers pursued that idea and what they learned.

The **brief profile** is the default. In about two minutes, you get a short career sketch across institutions, one worked example of that reasoning, a tree of the main directions, a paper to read and a question to ask. Follow up by naming a branch, asking a question or requesting a missing section such as collaborations.

Ask for the **full profile** to get the career timeline, research tree, branch maps, the reasoning behind key turns in each branch, collaborators, recent work, discussion questions and reading paths in one response. Scientific turning points determine how many papers to include.

[One set of readings, two questions](docs/synthesis-pilot.md) shows how a research trajectory and a proposed field review can draw different conclusions from a common set of sources.

## Customize and verify the installation

Add or remove Markdown files in the installed [`read-paper/components/`](.agents/skills/read-paper/components) directory. Give each a descriptive filename and an opening sentence that states when to use it. For example, add `uncertainty.md`, start with `Use when the reader asks how uncertainty propagates.` and describe how to teach it. Ask `$read-paper` as usual. Keep a single top-level `SKILL.md`. No registration or build is required. Removing a component disables work that depends on it. Other tasks remain available. Back up custom files before upgrading.

Run `python -m unittest discover -s tests` at the repository root to check the default bundle and notes helper. Use the [reading cases](tests/reading-cases.md) to evaluate what the reader actually learns.

## Acknowledgment

[PaperForge](https://github.com/FeijiangHan/PaperForge) inspired the exercise of reconstructing a research idea from prior knowledge. Its [reading workflow](https://github.com/FeijiangHan/PaperForge/blob/main/.agents/skills/paper-reading/SKILL.md) also motivated the use of counterexamples and small reproduction checks. Read Paper develops these ideas into a multilingual lesson with paired argument maps, separate treatments of theory, measurement and simulation, and a way to trace research groups.

## License

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE) · [Upstream text](https://github.com/the-shop/mitnc/blob/v1.1/versions/MITNC-1.0/LICENSE)

This source-available license excludes the parties defined in Section 2. Section 2(c) covers independent users' choice of tools. Keep the [bundled license](.agents/skills/read-paper/LICENSE) with any copy of the skill.
