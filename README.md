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

Attach a paper or provide a title, DOI, URL or excerpt. The skill follows the language of your request. Each self-contained note introduces key terms with their English equivalents and expands abbreviations on first use.

| Goal | Example request |
| --- | --- |
| Survey a batch | `$read-paper Give me a paragraph and an argument map for each paper. Which results are comparable?` |
| Practice research design | `$read-paper Teach me the background and let me propose the first experiment.` |
| See a worked solution | `$read-paper What would you try from first principles? Show me before explaining the published design.` |
| Work through the evidence | `$read-paper Follow one trajectory from the raw positions to the statistic in Figure 2. Explain each assumption.` |
| Finish in one pass | `$read-paper Read the full paper, cover all figure panels, and compare our design with the authors' route. Write the notes in Spanish.` |
| Trace a group | `$read-paper Find the corresponding author's key papers, recent directions and documented collaborations.` |

## How strong is the evidence?

All three modes evaluate the support for individual claims. A reliable measurement can leave the mechanism open. The lesson identifies the comparison that matters, the strongest conclusion it supports and the method or control that sets the limit.

- **Overview.** Each paragraph and map preserves that distinction, even when only an abstract is available.
- **Close reading.** Trace the measurement, derivation or simulation behind the result. Check which alternative the evidence can distinguish.
- **Research program.** Follow the evidence behind each turning point. Identify shared data and independent tests of the group's interpretation.

## What an overview looks like

Each paper gets a short note and a map. A batch ends with a comparison across papers. Here is a constructed example, with hypothetical observations.

**Does a shallow short-time slope imply subdiffusion?** A tracking study measures the same sample at two localization precisions. The short-lag mean squared displacement (MSD) rises more slowly on a log–log plot when localization is less precise. When localization errors are independent across frames and independent of the motion, a constant error variance adds a fixed offset to the MSD at positive lags. That offset can flatten the slope even for ordinary diffusion. The comparison supports a contribution from measurement error. Whether subdiffusion persists after calibration remains open.

```mermaid
flowchart TD
    Q["Why is the short-lag slope shallow?"] --> M["Genuine subdiffusion"]
    Q --> E["Position measurement error"]
    M --> T["Vary localization precision at fixed sample dynamics"]
    E --> T
    T --> R["Lower precision gives a shallower apparent slope"]
    R --> I["Measurement error can contribute"]
    I --> U["Does a residual effect survive calibration?"]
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
