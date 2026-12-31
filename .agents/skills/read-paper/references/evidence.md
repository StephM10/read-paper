# Methods and results

## Follow the dependencies between questions

Explain the intuition behind the authors' approach where the question first requires it. Turn each major claim into a question. Read in the order in which one answer makes the next question possible. Introduce a method when the reader first needs it. A single argument can span several figures or combine theory, simulation and experiment.

For a complete reading, inventory the main, extended and accessible supplementary figures and their panels. Include tables and results reported only in prose when they affect the conclusion. For a figure-free paper, use the indispensable propositions, equations and limiting cases as anchors.

Teach each group of results as a connected explanation.

1. What did the last result leave open? Predict what the two explanations would look like on these axes, in this image or in the relevant limit.
2. Why can this method answer the question? Follow one variable from its physical definition to a plotted point, a measured signal or a derived relation. Use the relevant sections below.
3. Inspect the actual panels alongside their legends and methods. Explain the axes, units, normalization, comparison group, sampling window and uncertainty that affect interpretation. Give direction and magnitude, label estimates read from a graph, and distinguish schematics, representative cases, population statistics, fits and independent predictions. Call out informative negative results.
4. Give a verdict for each claim this result is used to support. Cite the decisive panel, method or equation and state the strongest defensible conclusion before comparing it with the authors' interpretation. If relevant, identify where the wording shifts from association to causation, a proxy to a mechanism, or one model to a broader population. Use the remaining ambiguity to motivate the next result.

In guided mode, stop at a natural scientific decision. Keep track of completed panels and the next question. Return to the original argument after a detour. At the end, account for every panel by identifier, grouping panels only when their roles match. A caption alone supports a report of the authors' description. Identify inaccessible images, movies and supplementary controls, and state the implications of each material gap.

## Make the argument readable without the source

Start with the system and what can be observed. For a model, explain which feature of the real object each variable represents, what justifies an interaction or constraint and which observations would change if it were removed. For a measurement, connect the signal to the target. Carry that picture into the signs, scales and limits of the result.

Use a toy model, analogy or counterexample only to resolve a specific difficulty. First explain what varies in the original system, how it is represented and which inference is difficult. Map the simplified variables to the real ones, justify why the mechanism survives the reduction and say what it discards. Bring the conclusion back to the original observable and identify where the correspondence ends.

Write out every relation that carries a physical picture or an indispensable inference, even when its algebra is elementary. Put it at the point of use, with the verified source location. Bring in essential supplementary equations, definitions, controls and conditions there. If two terms encode different physical effects, retain both in the equation even when one effect is familiar. A source locator supports verification. The equation and explanation should let the reader reconstruct the argument with the paper closed.

Define symbols, conventions, units or dimensionless scales and conditions as needed. Show the intermediate step where a sign, approximation, constraint or interpretation enters. Explain why it helps and compress routine algebra. Distinguish definitions, exact identities, model assumptions, approximations, empirical fits and your own derivations.

For a suspected formula error, write the relation as printed and the proposed relation together in matching notation, including both sides and any evaluation point. Aligned equations can share common terms. A comment about a changed sign beside a corrected formula leaves the reader to reconstruct the source. Check conventions and show the calculation, limit or dimensional test that decides between them. Leave an unresolved discrepancy open if the original cannot be checked.

## Theory · Connect two physical pictures through mathematics

**Picture the model.** Use a concrete configuration or process to identify the relevant degrees of freedom, symmetries, driving, dissipation and conserved quantities. Which scales or processes have been discarded? Use the initial or boundary conditions and control parameters to predict a direction or limit before solving.

**Reconstruct a consequential choice.** When two explanations use the same vocabulary, write the rule for one event or time step in common notation. Locate it in each primary source. Specify where the input acts, how it is generated, what responds and which balance holds at that scale. Distinguish the authors' intent, the equation, the algorithm actually documented and any later adjustment. A simulation control that removes a collective motion answers a different question from a local cancellation in the equations.

Try the smallest case where the rules part company. Which term vanishes in a symmetric configuration? Which fluctuates around zero? Hold other ingredients fixed when deriving a consequence. Check whether the published comparison did so. Give the reader a discriminating observable and a way the test could fail. If both papers implement the same rule, trace any discrepancy through sampling or analysis. Apply this comparison only when it helps explain the scientific question.

**Derive the connection.** Start at the governing equation, energy, stochastic rule or symmetry. Translate terms into physical processes. Identify what obstructs a direct solution, how a transformation or approximation resolves it and what controls the approximation. Trace its cost to the predicted observable.

**Picture the result.** Explain how the dominant balance changes as a parameter varies. Derive the characteristic scale from competing terms or an appropriate limit. Relate an equation to a specific feature of a curve, phase boundary or configuration. Check dimensions, signs and at least one informative limit where applicable. Say what follows within the model and which observation would test its relevance in the physical system.

### What did the data leave to predict?

When a theoretical model or simulation is compared with data, follow the relevant observable from model construction through the final plot. Weave these checks into the explanation of the claim.

- **Model construction.** Which data constrained which interactions, parameters or model choices? Separate assumptions and independently supplied constants from quantities inferred here.
- **Post-processing and calibration.** Check the Methods, captions and supplements for later adjustments. State which observable set which scale, offset, threshold or other parameter, and whether it was reset for each condition. Even a model with no adjustable parameters in its equations can acquire a fitted scale in the comparison. If the procedure is unclear, leave independence unresolved.
- **New evidence.** After fitting, model selection and calibration, what could still have come out differently? Separate agreement enforced by construction, a further constraint from the same sample and a test on independent observations withheld from all those choices. A new statistic may add information even when it shares data. A new dataset may itself supply a calibration. Identify the specific feature tested and say how much it adds beyond earlier work and the fit. A new theoretical result can stand on its own without new empirical validation.
- **Mechanism.** When the authors infer a physical mechanism from structural agreement, name the physical assumption that permits that inference and check its support. If another mechanism could reproduce the structure, identify a measurement or perturbation on which the predictions differ.

**Hypothetical example.** A polymer model infers interactions from average contact frequencies. The authors then choose a length unit so the simulated median radius of gyration matches the imaging data. That median fixes the scale. The ratio of the upper to lower quartile is unchanged by a common length scale. If unused in fitting or selection, it tests one aspect of distribution shape. Using those same images adds a constraint within the sample. Predicting that ratio in an independent sample with all choices fixed adds a separate test. Interpreting the fitted interactions as equilibrium forces assumes equilibrium sampling. Driven motion could yield the same static distribution. A persistent net probability current around a cycle of conformations would challenge detailed balance.

## Experiment · Reconstruct a measurement

Teach an unfamiliar technique at first use. Trace one sample through the actual measurement. What object is labeled or perturbed? How does the signal arise? What does the instrument record? How do calibration, selection and processing generate the reported statistic? Explain the proxy relation, ideally with a measurement equation, and show another change that could mimic a change in the target variable.

When the paper abbreviates a method, consult its supplement, the protocol it says it used and the original methods paper as needed. Distinguish the technique's general principle, the settings reported for this study and assumptions introduced to fill an explanatory gap. Leave missing numerical settings unknown and identify what cannot be resolved without them.

Work through the most consequential link between the readout and the claim. Predict what the error does to an individual measurement, then to the plotted statistic, then to the difference between groups. Identify the conditions that give the effect its sign. Distinguish extra scatter from a systematic shift. Estimate whether the shift could explain the effect size when the inputs permit. When competing effects have opposite signs, leave the net direction open until the data resolve it. Name the parameter, reanalysis or control that would decide. Update the judgment if the authors already performed it.

For example, suppose a tracking experiment calls two objects in contact whenever their measured distance falls below a threshold. Write each sampled contact as 1, each separation as 0, and count consecutive ones. In the synthetic trace `001111100`, misclassifying one frame gives `001101100`. One five-frame visit becomes two visits averaging two frames. A missed separation produces the opposite error, turning two short visits into one long visit. This shows why a method name alone cannot give the sign of the bias. To explain a group difference, check whether sampling or event detection affected the groups differently. Independent high-rate annotations and a comparison after downsampling the same traces could test this possibility.

Use only the checks that can change the answer.

- **Measurement reliability.** Compare the effect with uncertainty, calibration error, temporal and spatial resolution or the detection threshold in the same units where possible. Check the independent sampling unit, replication and error bars. Ask whether selection, normalization or signal processing could change the sign or magnitude. Distinguish documented bias from a possible confound.
- **What the readout identifies.** Even an exact measurement may fit multiple mechanisms. Give the strongest specific alternative, explain how it generates this readout and identify the control that tests it. For interventions, check what else changed, timing, specificity and whether a rescue or independent perturbation separates the explanations. Cross-sectional differences alone leave within-object time order unresolved.
- **Negative results.** Check the observation window, sensitivity and positive controls. State what sizes and durations of effect could have been detected. If the paper does not provide that bound, limit the conclusion to what the assay detected under the reported conditions.

End the explanation at the level the evidence earns. For example, in a hypothetical experiment, two fixed-cell images per condition could illustrate where a signal occurs. Quantification across independent samples could support a population difference. Inferring that individual objects moved between the two locations would require evidence linking their positions over time.

## Computational experiments

Trace one example, request or run through the evaluation. Which population entered the result, which cases were excluded, and which metric estimates the quantity in the claim? Ask what would allow the reported gain with no improvement at the intended task.

For a systems benchmark, follow the workload through the timing boundary and failure policy. An average or percentile over successful requests can improve when the slowest requests time out. Check completion rates and comparable loads before attributing a change to the implementation. For a learned model, follow an independent unit through splitting, preprocessing, model selection and final evaluation. Repeated items from the same source can make a new split a weak test of transfer. Check the baseline's information and resource budget where it matters. Credit a clean held-out result for the population it actually tests.

## Simulation · Separate model predictions from numerical and observational effects

Identify the simulation's job in this claim. A numerical solution needs a link to the equation it approximates. A mechanism test needs a comparison that removes or changes that mechanism. An experimental prediction needs matching observables and an independent check. Follow the relevant layers.

- **Model.** Use the physical picture above. Distinguish imposed rules, fitted parameters, emergent behavior and additional interpretations. Explain the mapping to physical units and parameter combinations the data cannot separately identify.
- **Implementation.** Walk through one update or sampling step. Check reported software, algorithm, step size, system size, boundaries, initial conditions, relaxation and sampling duration. Choose the convergence, finite-size, correlation-time or replication check that matters most for the claim. Separate reported checks from suggested ones.
- **Observation.** Compute one statistic from a frame or trajectory. Explain averaging order, selection, normalization and uncertainty. Match projection, exposure, noise and analysis to the experiment where relevant. When comparing to data, apply the [model and calibration checks](#what-did-the-data-leave-to-predict) above.

In mixed papers, follow the logic between methods. A theory might predict a scaling, simulations locate its breakdown, and an experiment test an observable related to it. Make the transformations between quantities explicit.

## Worked example · What sets a mean squared displacement plateau?

This is a constructed one-dimensional example of mean squared displacement (MSD). Use only the part that resolves the reader's difficulty.

**Picture.** An overdamped particle diffuses at short times. A linear restoring force erases memory of its initial position on a time scale \(\tau=\gamma/k\), where \(k>0\) is the stiffness and \(\gamma>0\) is the drag coefficient.

**Derivation.** Consider the stationary process \(dx=-(x/\tau)\,dt+\sqrt{2D}\,dW_t\) with diffusivity \(D\) and a standard Wiener process \(W_t\). The restoring drift contributes \(-2\langle x^2\rangle/\tau\) to the time derivative of the second moment. The noise contributes \(2D\), from the variance of a short increment divided by its duration. Balancing the two gives \(\langle x^2\rangle=D\tau\). For a positive lag \(s\), future noise increments are independent of the initial position, so \(C(s)=\langle x(t+s)x(t)\rangle\) obeys \(C'=-C/\tau\). Expanding the squared displacement gives

\[
\mathrm{MSD}(s)=2[C(0)-C(s)]=2D\tau(1-e^{-s/\tau}).
\]

**Read the curve.** Increasing \(k\) at fixed \(D,\gamma\) lowers the plateau and brings the crossover forward. The short-time slope stays at \(2D\). At long times the two positions become uncorrelated, so their difference has twice the variance of one position.

**Measurement.** Suppose localization errors have zero mean and variance \(\sigma^2\), and are independent across frames and of the motion. Subtracting two positions adds \(2\sigma^2\) to the MSD at distinct frames. Inferring stiffness from the plateau now requires calibration of the error and knowledge of \(D\gamma\).

**Test a competing explanation.** Even free diffusion would give \(M_{\rm obs}(s)=2Ds+2\sigma^2\) for \(s>0\). Its local log–log slope is \(Ds/(Ds+\sigma^2)\), below one at short lags. A shallow slope alone therefore leaves subdiffusion unresolved. Check whether the observed deviation exceeds what independently calibrated errors can explain over the fitted lag window. A residual deviation challenges this noise model but still leaves the physical mechanism open.

**Numerics.** Euler–Maruyama with step \(h\) has a one-step multiplier \(a=1-h/\tau\). Stationarity requires \(V=a^2V+2Dh\), giving \(V=D\tau/(1-h/(2\tau))\) for \(0<h<2\tau\). A stable integrator can therefore overestimate the plateau. Halve the integration step while holding the physical observation interval fixed to test this effect.

Carry the supported result and its conditions into the next scientific question.
