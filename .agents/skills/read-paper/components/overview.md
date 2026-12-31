# Overview

Assume the reader has read only the abstract and perhaps part of the Introduction. Help them explain why each paper was needed, how its central idea works and what its evidence settles. Use this same unit for a single paper, a batch or input to a larger task. A note or report keeps overview depth.

## Teach the foundation before using it

For a direct overview, deliver each entry below. When another task uses this guide to understand a paper, reuse its reasoning and evidence links at the requested scale.

Begin with the scientific question or paper the reader actually supplied. If a shortlist is available, verify the primary sources behind it. A selection rationale cannot establish the paper's result. Move to a specific passage, figure or derivation when the verdict turns on it. If that requires sustained work, say which step deserves a close reading and why.

Before drafting, ask what the reader would have to look up to follow the argument. Include inherited models, methods and observables even when all the authors take them for granted. Expanding an acronym alone leaves the mechanism unexplained.

When several papers rely on the same idea, open that group with the common question and **one short teaching paragraph or annotated sketch**. For a prerequisite unique to one paper, teach it in that entry at first use. Compress what the reader has already explained. Skip a separate opening for unrelated papers.

Start with things the reader can picture. Show what moves or changes, what rule connects the parts and how that produces an observable. For a shared measurement, explain what generates the signal and what it can resolve. If the paper only names the idea, check its cited source or schematic when accessible within scope. Attribute it separately. Distinguish the model's assumptions from evidence for them.

Check the explanation mentally. Could the reader sketch one event and explain the effect of changing a key ingredient? If the answer still depends on another unexplained term, unpack that step before moving on.

## For every paper

Identify the paper by title, year and a verified link or supplied identifier. Merge a preprint with its published version when their identity is established. Mention material changes. Give each distinct paper both items below, even in a long batch.

1. **One short paragraph.** Aim for three to five sentences. Explain the reasoning that the reader needs to follow the map. Define essential unfamiliar terms in place.
2. **One compact argument map directly below it.** Use the language of the note. Keep the same diagram format for every paper, regardless of batch size.

Check completeness across the whole entry. Cover the motivation, new idea and physical picture, how the authors tested or derived it, any predictions, what they found and how far the evidence supports their conclusion. Distribute that reasoning between prose and map without duplicating each step. For transfer claims, explain what was fitted, what stayed fixed and how predictions compared with observations under the new conditions. Distinguish failed predictions from untested cases.

## Build the map around the scientific question

Open the map with the observation, tension or gap in earlier work that motivated this paper and the specific question it raises. A single question can convey both. Even when several papers share a background explanation, keep each paper's own motivation visible in its map.

Make the critical step of the first-principles reconstruction visible in this same map. For example, show what an old measurement cannot distinguish and which new observable would separate the alternatives. Use the distinction available at the time. Label your proposed test as hypothetical and keep it separate from what the authors actually did. If the paper reports a surprising pattern, show the expectation it challenged.

Choose the evidence that answers that question. Show the idea behind a comparison when the reader needs it to see why the test matters. Group findings by what they resolve. Panel numbers locate the evidence and need not determine the order. Close with a direct answer at the level the evidence supports. Keep the layout flexible and leave secondary details in the prose.

- **Show the decisive pattern.** Give the direction, ordering or magnitude relative to the relevant baseline. Include any null or conflicting result that limits the claim. For theory, show the derived relationship and its regime.
- **Point directly to the evidence.** Put the figure and panel beside the finding on the map. Add the column or condition when one panel shows several comparisons. A shared label can cover several results if the correspondence is unambiguous. Use only locations you checked. With just an abstract, mark the result as reported there. Leave an unavailable outcome unresolved.

Check the map on its own in both directions.

- Hide the results and conclusion. Can the reader tell what was puzzling and which question the study set out to answer?
- Hide the paragraph and the conclusion. Can the reader infer the answer and its limits from the remaining evidence? If reversing a decisive result leaves the diagram unchanged, add the missing comparison.

Check that the answer addresses the opening question. To save space, trim secondary findings before cutting the motivation.

## Explain the new idea at overview depth

**Motivation.** What was known at the time? Which alternatives still looked alike, or which prediction was out of reach? Explain what would resolve that gap before introducing the authors' solution. Connect the paper to the specific part of the foundation it uses, changes or challenges. Name what it adds. A shared assumption can remain untested across many papers. Avoid unsupported claims of priority.

**Physical picture.** Show the new step in one or two sentences or a small branch of the same map. Reuse the shared explanation without repeating it. Choose the explanation that fits the contribution.

- For theory or simulation, picture one update. What acts on what, where does its magnitude or direction come from, and what changes as a result? If a constraint matters, say whether it holds at each event, on average or after processing. Use one short equation or sketch when it makes the distinction clearer. Distinguish imposed rules, fitted quantities and emergent behavior.
- For an inverse problem, trace the steps from the input data to an inferred quantity and back to a prediction. Explain what remains unidentified if different mechanisms fit the same data.
- For an experiment, follow one event into the measured signal. Explain how the method shapes the signal and which explanations it can distinguish.
- For a discovery with an unknown mechanism, show the pattern that changed the question and leave the mechanism open.

**Critical reading.** For each central claim, state the strongest conclusion the comparison supports and why. Credit the control that resolves an objection. If an alternative survives, explain how it could give the same result and name a discriminating check. Keep the judgment next to the result it qualifies.

When a model is compared with data, [check what remained to predict](../references/evidence.md#what-did-the-data-leave-to-predict). In describing the advance, state any calibration that affects the claim and say what the comparison tested beyond the fit and whether the evidence was independent. If structural agreement is used to argue for a mechanism, name the extra physical assumption.

### Worked example with fictional data and panel labels

Can one drag estimate predict a trapped bead's relaxation time at higher trap stiffness? In an overdamped harmonic trap, doubling the stiffness doubles the restoring force at a given displacement, so the mean displacement should decay twice as fast at fixed drag. The authors estimated drag from a 12 ms relaxation time at stiffness k (Fig. 1a) and used that estimate unchanged at two higher stiffnesses.

```mermaid
flowchart TD
    Q["Fitting one stiffness leaves the others untested.<br/>Can the same drag predict relaxation in stiffer traps?"]
    Q --> A["Fit drag at k using 12 ms (Fig. 1a)<br/>At fixed drag, doubling stiffness halves relaxation time"]
    A --> B["2k · 6 ms predicted, 6 ms measured (Fig. 1b)"]
    A --> C["4k · 3 ms predicted, 5 ms measured (Fig. 1c)"]
    B --> D["Both relax faster as predicted.<br/>Only the time at 2k matches at the reported precision."]
    C --> D
```

## Work within the available evidence

Start from the abstract and relevant introduction. When accessible within scope, check the schematic or passage that explains the idea, the decisive result and the method or control most likely to change the verdict. Cite the specific panel, table or passage inspected. If the verdict hinges on a named technique, [trace the measurement](../references/evidence.md#experiment--reconstruct-a-measurement) far enough to explain how its main limitation affects this comparison. For a performance claim, [check what entered the metric](../references/evidence.md#computational-experiments). Reserve a full derivation or panel walkthrough for close reading.

With an abstract alone, attribute the reported finding and identify one decisive check. Label any added physical intuition as inference. The stated readout may already rule out a claim, but unseen analyses and unmentioned controls remain unassessed. Never fill a gap in the paper's method from its name.

With only a title, try to locate the paper. If it stays inaccessible, map the stated topic to the missing evidence and leave the judgment open. For a spoiler-free request, keep the opening to prior knowledge. Let the reader design a test before revealing the authors' route.

## Across papers

After the individual entries, write one synthesis paragraph. Identify the shared question when there is one. Show what each paper inherited and which new question it could address. Ask what removing a paper would change in our understanding. Trace a shared dataset, a distinct regime or a conflicting result when it changes that answer. Separate independent confirmation from a new use of the same observations. If two models address the same phenomenon, ask why each modeling choice was plausible and put the same minimal configuration into both. Show one consequence of the differing rules before comparing the reported observables. If the rules coincide and only sampling, normalization or calibration differs, explain that difference instead. Compare results where the scales, observables and populations allow it. Recommend one high-value follow-up check when justified. An optional cross-paper diagram supplements the individual maps. For a single paper, stop after its own entry.

If asked for paired maps, first sketch the test justified by the prior problem and state what outcome would change that proposal. Then show the published comparison and result at the same decision point. Preserve the distinction when condensing either map.
