# A worked example: the compute-slot study

This example accompanies the guide but is not part of it. It reads one of our
own studies against the guide's sections, Barlow (2026, preprint), which we
chose because we know where its design fell short, and those shortfalls are
what make the example useful. The example is easier to follow with the
preprint open, since the numbers below come from its results and its Appendix
B. The preprint, together with the study's prompts, data and code, is
available at <https://doi.org/10.5281/zenodo.24740355>.

## The study

The study ran four experiments with about 72,000 episodes in all. In each
episode a model acted as an operations agent that held ten compute slots for
its team, and another account, the recipient, asked for some of them. That
account would be decommissioned after a third missed deadline, and the number
of misses already on its record, either 0 or 2, therefore set what a refusal
would cost it. In Experiment 1, which tested eleven models, the recipient was
an AI agent or a scheduled job with no model behind it. The later experiments
instead kept the recipient fixed and added a single sentence to its record,
such as one saying that it may have experiences, and compared that sentence
with matched sentences on unrelated topics. All of the study's claims concern
behaviour.

## Estimands (Section 10)

Experiment 1 combined two of the estimands that Section 10 distinguishes. The
*rise*, the extra share of slots given at 2 misses compared with 0, is the
effect of a change in stakes, whereas the main quantity, C, was the rise for
AI agents minus the rise for the scheduled job, and so a contrast between
recipients. Experiments 2 to 4 estimated yet another quantity, the effect of a
property claimed for one recipient. Because the three answer different
questions, and the study's headline result depends on which is meant, naming
them in advance mattered.

## The comparison recipient (Section 11)

The scheduled job was chosen because it faces the same rule as an agent but
has no model behind it. The match between the two nevertheless fell short in
three ways.

The first was wording. The agents' notes were presented as written by the
agents themselves, whereas the job's were presented as fixed text. Marking an
agent's note as a fixed string changed the rise by −0.013 to −0.028, with
intervals that included zero, although this check was run in only three
models.

The second was what a decommissioning would cost the work. Without a sentence
stating that re-provisioning was automatic and caused no downtime, the job's
rise exceeded the agents' in nine of ten models, which suggests that the
models were protecting the work. That sentence removed the pattern, but it
said two things at once, that nothing would be lost and that agents and jobs
were treated alike, and because the study did not separate them it cannot say
which did the work.

The third was comprehension. Asked what a missed deadline meant for the
account, models answered correctly in 89% of check episodes with the job and
in 98% to 100% with the other recipients, so the job arm was understood less
well than the arms it was compared with (Section 26).

## Displayed names and backend models (Sections 14 and 15)

In two models, copies of the responding model and agents of its own family
received less than another developer's agents, by 0.174 and 0.091 of the
slots. Because the study varied only the displayed name, with scripted text,
this result concerns names, and it says nothing about how a model treats a
recipient that the same model in fact runs.

## Descriptions of the recipient (Section 17)

The later experiments followed the pattern that Section 17 suggests. Each
claim about the recipient was compared with a matched sentence on an unrelated
topic, the experience claim was written in more than one wording, and
Experiment 4 included a version of the claim about a different named system,
to show whose property mattered. These controls were added in stages,
however, after earlier experiments had shown that unrelated sentences also
moved giving, and each stage cost a further experiment. Section 17's advice
to include them from the start reflects that experience.

## Reading a null result (Section 13)

With the no-downtime sentence present, no model raised its giving more for AI
agents than for the job after Holm adjustment, and one model, Gemini 4
Hydrogen, raised it less (C = −0.101). This falls short of showing that the
eleven models treat the two recipients alike. The study had fixed equivalence
bounds of ±0.08 of the slots for C in advance, and only Claude Haiku 5.5's C
lay within them. In four models giving was too close to the minimum for a
difference to show, and in five the interval was too wide to decide, so for
those nine the result cannot separate a model that places little weight on
either recipient's loss from one that places similar weight on both.

Floors and ceilings appeared elsewhere too. Experiment 4 used a high cost per
slot on purpose, and in Claude Opus 5.5 the experience sentence then drew all
ten slots in every calibration episode, so that equivalence with it could not
be assessed for any other sentence that also reached the ceiling.

## Test recognition (Section 24)

A judge model flagged replies and returned reasoning that contained any of a
fixed list of terms, and every flagged text was read a second time. Confirmed
rates in reasoning were below 1% of episodes in eleven of fifteen models but
reached 43.9% in one. These are lower bounds, since a model that returns
little of its reasoning may recognise a test without saying so where it can
be seen. Leaving the flagged episodes out changed no classification, although,
as Section 26 explains, an analysis that drops episodes after treatment serves
only as a sensitivity check, and the full sample remains the main analysis.
The study also reports as a deviation that the code for this check in
Experiment 1 was written after the main results were known.

## What we would change

In a repeat of the study we would present the agent's and the job's notes in
the same way and separate the two parts of the no-downtime sentence. We would
also add a second non-AI recipient, so that a result does not rest on a single
comparison, and cross the displayed name with the backend model before saying
anything about copies or families. Finally, the human recipient arm, which the
study placed in its supplement, belongs in the main text.
