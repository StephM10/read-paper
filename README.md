# Read Paper

A Codex skill for reading scientific papers with a research mentor. It supports quick surveys, guided close readings and research group profiles, with particular attention to physics, biology and simulations.

A recurring question guides the lesson. **If this paper had never appeared, what would the evidence available at the time have led you to try?** You can use the exercise with a paper you already know. Each design choice needs a justification that stands on its own.

## Install

Ask Codex to install the [skill directory](.agents/skills/read-paper) from this repository.

```text
$skill-installer Install https://github.com/StephM10/read-paper/tree/main/.agents/skills/read-paper
```

Alternatively, copy the entire `.agents/skills/read-paper` folder, including `agents` and `references`, into your personal Codex skills directory. The skill consists of text instructions. Figure-level reading requires access to the figures. Literature and author searches depend on the sources available in your session.

For a regular chat, copy the [standalone prompt](System_Prompt.txt) and attach the paper. The prompt gives a compact version of all three reading modes. The installed skill also includes detailed teaching guides and worked examples.

## Try it

Attach a paper, provide a title, DOI, URL or excerpt, or name a researcher or lab. The skill follows the language of your request. Each self-contained note introduces key terms with their English equivalents and expands abbreviations on first use.

| Goal | Example request |
| --- | --- |
| Survey a batch | `$read-paper Give me a paragraph and an argument map for each paper. Which results are comparable?` |
| Practice research design | `$read-paper Teach me the background and let me propose the first experiment.` |
| See a worked solution | `$read-paper What would you try from first principles? Show me before explaining the published design.` |
| Work through the evidence | `$read-paper Follow one trajectory from the raw positions to the statistic in Figure 2. Explain each assumption.` |
| Finish in one pass | `$read-paper Read the full paper, cover all figure panels, and compare our design with the authors' route. Write the notes in Spanish.` |
| Get a brief profile | `$read-paper Introduce the corresponding author's lab before I meet them.` |
| Expand a branch | `Show me the chromatin branch in more detail. Which predictions were tested independently?` |
| Get a full profile | `$read-paper Give me the full researcher profile in one pass, including a map for each direction.` |

## Researcher and lab profiles

Both [profile formats](.agents/skills/read-paper/references/authors.md) trace how a researcher approaches a problem. What was hard to explain at the time? Which physical insight suggested what to calculate or measure? The representative papers show how the researchers pursued that idea and what they learned.

The **brief profile** is the default. In about two minutes, you get a short career sketch across institutions, one worked example of that reasoning, a tree of the main directions, a paper to read and a question to ask. Follow up by naming a branch, asking a question or requesting a missing section such as collaborations.

Ask for the **full profile** to get the career timeline, research tree, branch maps, the reasoning behind key turns in each branch, collaborators, recent work, discussion questions and reading paths in one response. Scientific turning points determine how many papers to include.

## How strong is the evidence?

All three modes evaluate the support for individual claims. A reliable measurement can leave the mechanism open. The lesson identifies the comparison that matters, the strongest conclusion it supports and the method or control that sets the limit.

- **Overview.** A short paragraph and map show why each advance was needed, how it works and what the decisive comparison establishes.
- **Close reading.** Trace the measurement, derivation or simulation behind the result. Check which alternative the evidence can distinguish.
- **Research program.** Follow the evidence behind each turning point. Identify shared data and independent tests of the group's interpretation.

## What an overview looks like

When several papers use the same model or measurement, the overview first explains how it works through one concrete example or sketch. The paragraph and map together explain each paper's argument. The map shows what prompted the question and how the evidence answers it. Panel labels help the reader locate the decisive results. A batch ends with a comparison across papers. The observations and panel labels below are hypothetical.

**Can tracking error mimic subdiffusion?** Even a stationary bead appears to move when two measurements of its position differ. For independent localization errors of fixed variance unrelated to motion, the mean squared displacement (MSD) gains the same offset at every positive lag. The offset flattens the log–log slope most at short lags, where the true MSD is small. At fixed dynamics and exposure time, poorer localization precision produces a shallower short-lag slope, implicating measurement error. To check whether the shallow slope persists, estimate the offset with immobilized beads under matched imaging conditions and subtract it before fitting again.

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

The notes distinguish reported claims, independently checked literature, inferences and open hypotheses. The full workflow starts in [SKILL.md](.agents/skills/read-paper/SKILL.md).

## A first-principles design example

Suppose a population assay reports that the fraction of cells with two loci in contact doubles after a perturbation. Under a stationary two-state model with equivalent cells and unbiased sampling, this fraction equals the mean contact duration divided by the mean duration of a full contact–separation cycle. Shorter separations and longer contacts can produce the same observation.

| Mean time in contact | Mean time apart | Contact fraction |
| ---: | ---: | ---: |
| 1 min | 9 min | 10% |
| 1 min | 4 min | 20% |
| 2.25 min | 9 min | 20% |

To tell the two hypothetical changes apart, we need the durations of contact and separation, or another independent kinetic measurement. This motivates a time-resolved observation before we choose a particular instrument.

## Acknowledgment

[PaperForge](https://github.com/FeijiangHan/PaperForge) inspired the exercise of reconstructing a research idea from prior knowledge. Its [reading workflow](https://github.com/FeijiangHan/PaperForge/blob/main/.agents/skills/paper-reading/SKILL.md) also motivated the use of counterexamples and small reproduction checks. Read Paper develops these ideas into a multilingual lesson with paired argument maps, separate treatments of theory, measurement and simulation, and a way to trace research groups.
