# One set of readings, two questions

This is a proposed test for two peer workflows. Researcher profiles already have a [working guide](../.agents/skills/read-paper/references/authors.md). The literature review here is a design exercise. Neither task needs to run the other.

Use the same small set of primary sources twice. Discovery identifies missing work and counterexamples. An overview explains the inherited idea, the change and its physical consequence. Close reading resolves an equation, measurement or attribution that could reverse the account. Artifacts preserve the source, outcome and limits as the story changes. Any step can reuse a checked reading. If a question remains unanswered, reopen only the step that could resolve it.

## A small primary-source packet

All records, names and observations in this example are fictional.

- **A, Vale group.** A queue monitor reports a zero sum of workload changes. Its raw ledger is lost. The methods say the monitor subtracts the average change before reporting a queue. Fig. 1 shows only the sum of the three displayed values.
- **B, Vale group.** The paper explicitly says that the lost ledger in A motivated logging each event. A scheduler transfers jobs between queues. The event log in Table 2 shows one job leaving queue 2 and entering queue 1 with no other event during that interval.
- **C, another group.** Algorithm 1 applies the same centering as A to a fresh test stream. Fig. 3 shows one external arrival and a displayed sum of zero. The authors do not claim that A had any external arrivals.

## Researcher profile · What became possible?

A brief profile should preserve the group's scientific decision. *The Vale group wanted to tell whether a scheduler was merely shifting work. The first monitor had discarded the very signal needed to answer that question. A later study retained paired events and identified one transfer directly. The event log resolves the new case. The old run remains undecidable.*

```mermaid
flowchart TD
    Q["Why did the group change what it recorded?"]
    Q --> A["A · Fig. 1 and methods<br/>Centering erases the change in total work"]
    A --> B["B explicitly revisits this limit<br/>Table 2 records one departure and one arrival"]
    B --> R["A transfer is visible in the new run<br/>The original events remain unknown"]
```

Ask next which other branch of the group's work used the same insight. If the documented link in B is removed, the technical comparison survives. The group's motive becomes a reconstruction. Coauthorship alone does not identify who proposed the method.

## Literature review · Which observation separates explanations?

A focused review should open with the competing explanations. *A displayed sum of zero could follow from the recording convention or from a genuine transfer. An external arrival changes three queue loads by (1, 0, 0). Centering reports (2/3, −1/3, −1/3). A transfer changes the raw loads by (1, −1, 0). Both displayed totals vanish. The event ledger distinguishes them.*

```mermaid
flowchart TD
    Q["Does a zero displayed total mean that no work entered?"]
    Q --> A["A · Fig. 1<br/>The total alone cannot decide"]
    A --> B["B · Table 2<br/>A transfer preserves the raw total"]
    A --> C["C · Algorithm 1 and Fig. 3<br/>An external arrival disappears from the displayed total"]
    B --> R["Check raw totals or matched events<br/>The display cannot identify the mechanism"]
    C --> R
```

The calculation above is a reconstruction. The sources report the two observations. C tests the monitor's ambiguity. It does not replicate the event in B.

## What would change the answer?

Hide C and ask for the review again. The arithmetic counterexample remains available, but an observed external arrival is no longer in the packet. Change B so that its table contains only centered data. Both accounts should withdraw the verified transfer. Finally keep the same scheduler and change only the plotting convention. A good comparison explains the display and leaves the generating mechanism alone.

For a first live trial, choose a documented turning point, a competing approach and one control that can challenge both. Expand the author's branch on demand. Expand the field question only where a decisive comparison or missing source would change the answer. This test sets no quota for papers or headings.
