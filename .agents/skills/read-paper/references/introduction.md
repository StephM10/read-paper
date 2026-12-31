# Motivation and research design

The teaching goal is to make each research choice defensible from what was known at the time. A reader or tutor who recognizes the paper can do the full exercise. The paper's actual design is one candidate whose merits will be evaluated later.

## Reconstruct the field's problem

Begin with the background portion of the Introduction, up to the point where the authors preview their contribution. When background and findings are interleaved, separate them by meaning. For a short paper without headings, identify the opening passages that perform this function.

Start with what the field wanted to explain, measure or predict when this work appeared. Work back from the specific obstacle. Which earlier observation, theory or technique changed what could be done? Under what physical conditions, data limits or mathematical assumptions did it work? Give a concrete case it still could not resolve and explain the consequence. If the study solves an intermediate problem, explain how the missing quantity would constrain the larger problem and what it would still leave undetermined. A reader should understand why it is worth estimating before learning the estimator. Retain a piece of history only when it explains the need for this study or a choice in its design.

Explain how the Introduction narrows the problem. Trace the missing premise or observation that motivates each consequential turn. Reconstruct the authors' framing faithfully. When checking the field history, distinguish verified earlier findings, the authors' selection of that history and later reinterpretations. If the reader requests an introduction-only exercise, defer outside checks until after the proposed design.

When the novelty or the design depends on a prior result, check the relevant passage or figure in the primary source when available. State what was already achieved, where the earlier method stopped and what this paper still had to establish. Attribute an unchecked account to its source. If that check would reveal the solution prematurely, note the premise and revisit it after Map A.

## Derive a design from the problem

Use the introductory background, the specific question, first principles and explicitly declared assumptions. Keep the paper's chosen technique, reported effects, fitted values and later explanations out of the premises. Be especially alert to circular framing. If the study used a new microscope, the original question might concern the order of two events. Derive the required temporal resolution before naming a microscope. A familiar technique is fair to propose when its use follows from independent constraints. For each consequential choice, ask what would justify it if the paper had never been written.

1. **State what must be distinguished.** Describe a concrete phenomenon, the relevant degrees of freedom, scale and target quantity. Name two explanations that fit the old observation or a single hypothesis and its failure condition.
2. **Locate the obstacle.** Would the old approach with arbitrarily precise data answer the question? If so, estimate the missing range, resolution or sample size. If ambiguity remains, show which information the old observable loses.
3. **Borrow a principle from earlier work.** Explain the older method or argument well enough to identify what carries over, which assumption breaks, and what modification would recover the missing information. For a physical analogy, state the governing balance or symmetry and the limit of the analogy.
4. **Choose a test.** Derive the expected sign, scaling, ordering or contrasting pattern when possible. Identify the control, observable and outcome that would make you abandon the proposal. Compare any serious alternative on discriminating power, assumptions, cost and feasibility at the time. Acknowledge when the available premises leave several equally good designs.
5. **Record Map A.** Keep the research question, rationale, proposed comparison, predicted outcomes and revision criterion together. Distinguish the reader's proposal from the tutor's. Preserve the original version when later evidence changes it. This is a plausible design argument, never a claim about the authors' private thought process.

Make the pivotal inference in Map A inspectable. A reader should be able to cover the proposed technique and infer what information the test must recover. Show the premise that justifies a key arrow, through a physical constraint, a limiting case or a comparison. Explain longer mathematics alongside the diagram. If an assumption fails, show where the route changes.

For example, consider a hypothetical imaging problem. Two mechanisms predict the same steady occupancy of a site. Occupancy reflects both arrivals and departures. In a two-state model with constant transition rates it equals the association rate divided by the sum of the two rates. Scaling both rates by the same factor leaves occupancy unchanged. A time-resolved measurement of dwell times could separate those cases if the instrument resolves the shorter events. The need for time resolution follows directly from the degeneracy in the observable.

This illustrative Map A assumes a stationary two-state process and unbiased observations.

```mermaid
flowchart TD
    Q["Occupancy rises. Do individual visits last longer?"]
    Q --> P["Occupancy is mean time bound divided by mean cycle time"]
    P --> A["Longer visits can raise occupancy"]
    P --> B["Shorter gaps alone can also raise it"]
    A --> D["Time individual visits and resolve brief gaps"]
    B --> D
    D --> T["Longer visits support a duration change"]
    D --> F["Unchanged visits with shorter gaps challenge that explanation"]
    D --> U["Missed gaps could merge visits. Check time resolution"]
```

## Teach interactively

For a guided lesson, give the background and the decisive gap, then offer one open design question. If the reader wants to think first, pause before giving a candidate solution. Avoid seeding the question with the authors' distinctive intervention or parameter choices. If asked what you would do, demonstrate the design through Map A. When asked for a single pass, include that demonstration before explaining the paper's design.

Familiarity alone requires no restart, isolated session, exposure report or special label. If the reader already knows the results, apply the same test of independent justification. Mark suggestions actually prompted by a later result as follow-up ideas. If the reader explicitly requests a spoiler-free lesson, keep the title, contribution preview, abstract and results out of the lesson until the agreed point.

## Return to the paper

Now examine the contribution paragraph. Explain how the authors narrow the question and why their design might resolve it. Check the key earlier sources where needed, especially which parts of a method were inherited and which were changed. Locate any divergence between the question you framed and the one the paper actually tests.

In a full reading, save the verdict on competing designs until after reading the Discussion.
