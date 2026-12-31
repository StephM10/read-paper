# From a scientific question to reusable evidence

[Read Paper](../.agents/skills/read-paper/SKILL.md) is the only entry point. Four [bundled components](../.agents/skills/read-paper/components) handle discovery, overview, close reading and reuse. A reading sets the scientific scope. A map or report carries that scope into the final presentation. A researcher profile uses the parts needed to explain a line of work. A future field review can use the same parts to compare explanations across groups.

```mermaid
flowchart TD
    R["read-paper<br/>What does the reader want to understand?"] -->|Find sources| S["Literature discovery<br/>Which study contains the test?"]
    R -->|Supplied paper| O
    R -->|In depth or specific question| C
    R -->|Existing reading| A
    S --> O["Paper overview<br/>What did this paper change?"]
    S --> C["Paper close reading<br/>Does the test work?"]
    C -->|Full reading per paper| D["Research design → Evidence → Synthesis"]
    O --> A["Paper reading artifacts<br/>What result and limit should survive reuse?"]
    C -->|Focused answer| A
    D --> A
    N["Relevant field or concept note<br/>Which earlier idea might transfer?"] -.-> R
    A -.->|Add a sourced change when learning is enabled| N
```

## What informed the design

This was a targeted methods search on 2026-12-31. It covered citation searching, reading pedagogy, measurement uncertainty, study identity and transfer between examples. The sources below informed specific decisions. Their findings have different scopes. The combined workflow has not been evaluated as a learning intervention.

- **Discovery.** [TARCiS](https://www.bmj.com/content/385/bmj-2023-078384) describes backward and forward citation searching. [PRISMA-S](https://pmc.ncbi.nlm.nih.gov/articles/PMC7839230/) specifies how to report literature searches for systematic reviews. For an exploratory question we start with the observable and alternative explanations, check references and citing work where possible, and report the coverage and stopping reason. A reader can request the exact search trail.
- **Overview.** [Keshav](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/keshav-paper-reading.pdf) separates reading into passes of increasing depth. [Carey, Steiner and Petri](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008032) give a question-led approach to scientific papers. Our first pass preserves the motivating puzzle, the physical idea and one discriminating result in the same entry. A reader should be able to infer a bounded answer from the map with its conclusion covered.
- **Close reading.** The [CREATE teaching method](https://pmc.ncbi.nlm.nih.gov/articles/PMC1931557/) asks students to work with hypotheses, data and possible next experiments. [PaperForge](https://github.com/FeijiangHan/PaperForge/blob/main/.agents/skills/paper-reading/SKILL.md) inspired reconstruction before revealing the authors' solution. We preserve the proposed test and the published test separately. For measurement, the [NIST treatment of propagated uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) motivates writing the relation between inputs and the reported quantity, including shared errors.
- **Artifacts.** The [Cochrane Handbook, chapter 5](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05) distinguishes a study from reports of the study. The [W3C Web Annotation Data Model](https://www.w3.org/TR/annotation-model/) describes ways of identifying parts of a source. We retain the version, evidence location and data dependency even in a one-sentence contribution. A new analysis can constrain a model while still using the original observations.
- **Learning between fields.** [Gentner, Loewenstein and Thompson](https://groups.psych.northwestern.edu/gentner/papers/GentnerLoewensteinThompson03.pdf) studied comparison between examples in negotiation training. We borrow a question for reading papers. Which relation survives the change of setting, and which premise breaks? A personal field note records the answer and the supporting source for future checks.

## Worked example · Does a slower camera always inflate displacements?

### Finding a useful connection

Begin with an apparent change in particle motion between recording conditions. A query about motion alone can miss a measurement paper. Adding the observable (mean squared displacement), the operation (exposure averaging) and an alternative term (dynamic localization error) leads to [Savin and Doyle, 2005](https://web.mit.edu/doylegroup/pubs/BiophysJ-Savin05.pdf). Their abstract distinguishes a position error visible on an immobilized probe from a contribution that depends on motion during exposure. This focused search stops at the measurement principle.

### What to understand first

A camera averages light over the exposure. Motion during that window smooths the measured trajectory, while independent position errors add scatter. An immobilized probe can help estimate the second term under comparable noise conditions. It cannot reveal the first effect because the probe is stationary. How could we see the two contributions separately?

### A derivation for the reader

Suppose illumination is uniform during an exposure of length $T$. Approximate a measured position along one axis by

$$
y_k = \frac{1}{T}\int_{t_k}^{t_k+T}x(t)\,dt + \epsilon_k.
$$

If errors are centered, independent between frames, independent of the trajectory and have variance $\sigma^2$, expanding the square of a displacement gives an additive $2\sigma^2$ at nonzero lag. Now take Brownian motion with diffusion coefficient $D$. Two such averages separated by $\Delta \ge T$ contain pairs of increments whose start times differ by $|u-v|$. Their overlapping time is $\Delta-|u-v|$. Averaging the increment covariance $2D(\Delta-|u-v|)$ over $0 \le u,v \le T$ gives

$$
\mathbb E[(y_{k+m}-y_k)^2] = 2D\Delta + 2\sigma^2 - \frac{2DT}{3}, \qquad \Delta=t_{k+m}-t_k.
$$

The mean of $|u-v|$ over this square is $T/3$. Each term has units of length squared. At fixed $D$ and $\sigma$, increasing exposure lowers the intercept of the line extrapolated from nonzero lag. At fixed exposure, more localization noise raises it. A near-zero intercept can hide both errors. These assumptions and the derivation are part of the lesson.

### What to keep

[Figure 7A and its caption](https://web.mit.edu/doylegroup/pubs/BiophysJ-Savin05.pdf#page=10) compare measured and simulated intercepts against diffusion coefficient times exposure. The map uses the authors' caption and the derivation above. It makes no independent estimate from the plotted points.

```mermaid
flowchart TD
    Q["Can a small intercept hide two measurement errors?"]
    Q --> A["Compare intercepts at different exposure times and noise levels"]
    A --> B["Fig. 7A caption · Simulation points follow lines of slope −2/3 against DT"]
    A --> C["Fig. 7A caption · Changing noise at fixed DT shifts the intercept"]
    B --> D["Noise and exposure can cancel for Brownian motion<br/>A small intercept alone cannot certify accuracy"]
    C --> D
```

A transferable field note would retain the distinction between sampling interval, exposure duration and noise, together with the source and the Brownian assumption. Sampling a computed trajectory less frequently changes the interval. Averaging positions before sampling changes the observation window. Check which operation a different field actually uses before transferring the correction.
