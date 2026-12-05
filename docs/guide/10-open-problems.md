# Part X. Open problems and reporting


For several of the problems raised in this guide we found no good answer in
any field. We collect them here, and then summarise what we suggest a report
should include.

## 38. Open problems

The first problem is that results change with small changes in design. Caviola
et al. (2026) report this of their own pilot, in which a difference between
human and AI requesters appeared in one task, with no comparable difference in
two others, and an interaction they found with one model "was less consistent"
in a replication with another. One response, which Section 5 follows, is to
treat such variation as noise to be averaged over many prompt versions.
However, the variation may also be a finding. A model whose treatment of other
AI systems shifts with the framing of the task may not have one stable
disposition to measure, and the amount of shift is then a quantity worth
estimating in its own right.

Research on the internal structure of language models offers one possible
account, which we mention with caution because no study links it to inter-AI
behaviour. Lu et al. (2026, preprint) describe, in three open-weight models, a
direction in the activations that measures distance from the default assistant
character, and report that models move along it during some kinds of
conversation, such as therapy-like exchanges and philosophical discussion of
AI. Gilg et al. (2026, preprint) report, also in open-weight models, that the
tasks a model chooses differ with the character it is prompted to play. This
literature uses the word *persona* for such characters. Beckmann & Butlin
(forthcoming) hypothesise that the space of personas contains distinct stable
regions, and describe the evidence as partial. If behaviour towards other AI
systems depends on which character a model is currently playing, then results
that change across prompts are what one would expect, and experiments would
need to measure or control the character. This is our conjecture, and none of
these authors makes it.

The second problem is that we found no shared, validated tasks. Each study we
read used its own scenario. Without tasks that several groups have used and
checked, results cannot be compared, and later questions about groups of
agents and about change over time lack a shared starting point. In our view, a
small set of tasks, each with a demonstrated ability to detect a known
difference, is the most useful thing the field could produce next.

The remaining problems were each noted in the section given, and we state them
briefly.

1. A model usually spends its principal's resources and not its own, so apparent concern for another AI system is entangled with loyalty to the principal (Section 20).
2. A non-AI system may not be free of interests in the model's eyes (Section 11).
3. We know of no positive control for a response specific to AI recipients (Section 13), and we found no study that probes or steers a model's representation of another AI system's moral standing (Part VII).
4. We know of no observable criterion for a model not recognising a test, and of no neutral apparent asker (Sections 24 and 25).
5. We know of no population of models to sample from, snapshots are replaced often, and copies of a model are alike before they interact (Section 33).
6. We know of no rule for counting episodes against any welfare cost, no validated indicator of distress, and nobody with authority to review a protocol (Section 36).
7. Whether matching the channel of a request changes a comparison between human and AI recipients has not been tested (Section 11).
8. Which of the controls in this guide matter most is unknown. A study that ran the same task with and without each control would tell us.

## 39. Reporting table

The table lists what we suggest a report include. Its first three blocks
follow the levels of claim (Section 12), and each block includes the rows
above it, while the last block applies to any study that claims generality
across wordings or models. The table is modelled loosely on the checklist in
Gupta et al. (2026) and is offered as a suggestion only.

| Claim | Report |
| --- | --- |
| **Any** | Model names and snapshot dates; the harness and its version; sampling settings requested and in effect (Sections 4, 8, 9) |
|  | Every prompt version in full, and how the versions were made (Section 5) |
|  | Outcome categories, including refusals, and whether outcomes were scored from statements or from the environment; for outcomes coded by a model, how the human-coded subsample was drawn and agreement by arm (Sections 6, 35) |
|  | Unit randomised, unit claimed about, number of replicates (Section 33) |
|  | Failure and exclusion rates by arm; the harness checks run (Section 8) |
|  | Parties that could be affected, false statements made to the model, exits offered and used (Part IX) |
| **Differential** | The estimand, and why the comparison recipient suits it (Sections 10, 11) |
|  | What was matched between recipients: wording, cost, channel, name format (Section 11) |
|  | Where the category of recipient varies, several displayed names per category, and what each signals to the subject (Section 14) |
|  | Comprehension rates and each measure of test recognition by arm, named as the measure it is; full-sample analysis (Sections 11, 24, 26) |
|  | Intervals for the estimand; equivalence margins for any claim of similarity; evidence that the measure can move (Section 13) |
| **Explanatory** | Which rival explanations were tested and which were not (Part V) |
|  | Whether the developer's guidance requires or forbids the behaviour (Section 20) |
|  | Who appeared to be asking, and whether that was varied (Section 25) |
|  | Whether the explanation rests on behaviour alone or also on internal evidence (Section 3, Part VII) |
|  | For internal evidence: the model and the source of its weights; how the layer, token position and direction were chosen; baselines for any probe; random-direction, text-level and dose controls for any steering (Sections 28, 29) |
| **Across wordings or models** | Results by prompt version and by model; number of pilots; a multiverse analysis where feasible (Section 34) |
