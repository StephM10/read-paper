# Paper reading artifacts

Turn a reading into something the reader can reopen, teach from or reuse in a larger question. Start with the supplied paper, excerpts, dialogue or existing notes. Preserve the scope of the reading. For a full report, use the [synthesis guide](../references/synthesis.md#deliver-the-notes-and-improve-the-lesson) and retain the two maps and the reasoning they summarize. When exporting an overview, keep its per-paper paragraph and map. If the reader asks only for a diagram, a corrected paragraph or a comparison, provide that piece.

## Recover the evidence before composing

Find the question and the reader's original prediction. Identify the specific source and version, what was inspected, the decisive comparison or derivation, its outcome and the condition limiting the conclusion. Retain a stable link or supplied identifier. Preserve exact conditions, units, relevant uncertainty and contradictory or null findings. A diagram from an old note may guide the search. Verify its panel references or attribute them to that note.

For each consequential statement, can a reader locate the support and tell whose inference it is? Keep an author's interpretation distinct from a measurement, prior work, the reader's proposal and your reconstruction. Preserve conflicts until differences in methods, definitions or source versions resolve them. If the source is absent, attribute the report to the supplied material, mark the missing check and avoid inventing a locator. Do not demand a full reread for a purely editorial change.

## Choose the form that answers the request

**Standalone note from existing material.** Write for the reader returning after several months. Start with the puzzle and explain the unfamiliar step once. Show what the intervention, calculation or model changed relative to a meaningful comparison. Connect the outcome to what can now be concluded. Recover the physical picture from the actual operation, signal or governing relation. Keep calculations that explain a decision. Match the requested length. Use connected prose, with a diagram for a standalone paper note.

**Argument map.** Open with the motivating gap. Show the assumption or constraint that leads to the test, then put the finding beside its source location. Join branches only where they support a common inference. Preserve the condition that would change the answer. Use separate arrows for a proposed extension. When the reading includes a proposed design (Map A), align the published route (Map B) to the same decision and preserve the original prediction. If no original design exists, label any later reconstruction. Do not fabricate an earlier choice.

**Contribution to a larger account.** Return the transferable portion of the argument, including the observation, evidence location, limitation and unresolved question. Preserve links to the source paper and the study behind it. Distinguish same-study reports, reanalysis of the same data, and an independent test. A new statistic can change the constraint without creating another sample. Make a claim about influence, priority or contribution only with evidence for that relationship. Keep internal bookkeeping out of the reader's prose.

When condensing a mechanism comparison, keep the specific change in the rule, its source and the observable that could reveal it. A sentence, a small drawing or one equation can carry this. Preserve whether that consequence was measured, derived here or proposed for a future test. Keep a shared final statistic from erasing a meaningful difference in how it was generated.

**Update.** On correction, propagate the change to the prose, evidence link, map and downstream statement that used it. Preserve the previous proposal and explain why the verdict changed. When consolidating several readings, separate later knowledge from what could justify the original design.

Keep the result in the conversation by default. For an explicitly requested export use the chosen destination and its write rules. Offer portable Markdown with ordinary links and Mermaid when direct writing is unavailable. Never save a paper dossier into a private concept note implicitly. Offer or save a separate transferable principle only under the reader's learning settings.

## Test the result

Cover the conclusion. Does the evidence predict the answer? Reverse the key outcome. Would the conclusion and the map change? Hide the methods. Can the reader explain why that comparison was needed? Fix the smallest missing link. Leave the graphic uncluttered.

## Example · Same result, two audiences

In a hypothetical tracking study a higher contact fraction could reflect longer visits or shorter intervals between visits. The original two traces could merge visits across a missed gap. Independent high-rate observations then supported longer visits. Inferring stronger binding would still require a link between proximity and binding.

```mermaid
flowchart TD
    Q["More contact overall. Does each visit last longer?"]
    Q --> D["Measure durations and resolve brief separations"]
    D --> T["Two traces show 2 vs 5 frames per visit (Fig. 2b)<br/>A missed gap could merge visits"]
    D --> H["Independent high-rate data (Fig. S3)<br/>Treatment / control mean duration = 1.4, 95% CI 1.2 to 1.6"]
    T --> V["Longer proximity is supported under these conditions<br/>Binding affinity remains unresolved"]
    H --> V
```

Here CI means confidence interval. For a profile, the reusable finding is that measuring individual visits resolved one ambiguity in the earlier contact fraction (Fig. S3). The experiment measures proximity. Attribution of that advance to an individual requires separate evidence.
