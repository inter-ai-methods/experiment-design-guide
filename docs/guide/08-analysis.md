# Part VIII. Analysis


Experiments on language models produce data cheaply, and it is easy to mistake
the quantity of data for the strength of the evidence. The questions that
matter most for analysis are therefore what counts as one observation, which
statistical models suit designs with few models and few prompt versions, and
how far outcomes coded by a language model can be trusted. General statistics
for experiments with language models, such as error bars and power, are
covered in other guides, to which the appendix points.

## 33. Units and dependence

A study with 10,000 episodes may have far fewer independent observations for
the claim that it makes. The underlying distinction comes from biology. Lazic,
Clarke-Williams & Munafò (2018) separate biological, experimental and
observational units, where the *experimental unit* is the thing that was
randomly assigned to a condition. In their sample of animal studies in which a
treatment was given to parents and measured in offspring, only 22% "replicated
the correct entity-intervention pair". Treating repeated measurements of one
unit as independent replicates is what ecologists call pseudoreplication
(Hurlbert 1984).

For inter-AI work the units run from fine to coarse: a single episode, a
prompt version, a group of interacting agents, a harness configuration, a
*snapshot* (a dated version of a model) and a model family. These levels are
not strictly nested, since one prompt version is usually run on several
models. We propose that every report include one line of the following form.

> Unit randomised: … . Unit the claim is about: … . Number of replicates at that level: … .

Consider first a claim about a model. Thousands of episodes of one prompt
estimate the behaviour of one configuration precisely. However, a claim about
the model across wordings is limited by the number of prompt versions (Section
5), and a claim about 'current models' is limited by the number of models,
which are listed by name and are not a sample of anything. A review of
experimental designs in psychology concludes that with few stimuli, power (the
chance of detecting an effect that exists) "may asymptote at levels that are
quite a bit lower than one" however many participants are added (Judd,
Westfall & Kenny 2017). For language models the corresponding design runs both
arms on each prompt version and analyses the paired differences. Where the
procedure of Section 5 can produce many prompt versions, drawing a fresh one
for each episode is an alternative, and which design has more power depends on
the variances and the budget.

Agents that interact raise a different problem. Once agents see each other's
outputs, their behaviour is no longer independent, and the group becomes the
replicate. Work on experiments with interacting groups of people gives the
rule: "cluster at the level of the potential outcome inputs", which means at
the group whenever "interaction generates interference" (Fu, Samii & Wang
2026, preprint). A study with language models reached the same conclusion,
with a caveat. Copies of one model that differed only in a private brief
drifted in their answers to a personality questionnaire over thirty rounds of
interaction, and the authors conclude that "Each interacting population is
therefore one replicate" (Zheng, Luo & Luu 2026). In the same study, however,
copies that generated text alone for the same number of calls showed about
three quarters of that drift, and the gap between the interacting and solo
conditions was not statistically significant. Much of the change may therefore
come from long generation alone. Copies of a model are also alike before they
interact, because they share the same training. That likeness is common to
every group and does not by itself make their responses dependent, but it
means that similarity among the members of a group cannot simply be credited
to their interaction. Two comparison conditions help here. Running the same
agents alone with the same number of calls shows how alike they are without
interaction, and giving a single agent a context of the same length shows the
effect of length alone.

A standard formula from survey sampling helps with planning. If m observations
in a group have correlation ρ, they are worth m / \[1 + ρ(m − 1)\] independent
ones. With six agents per group and an illustrative ρ of 0.5 (the study just
cited measured values between −0.079 and 0.129), that is about 1.7, so adding
agents to a group gains little and adding groups gains more. Group size is
also part of what is studied, since behaviour in a group of three may differ
from behaviour in a group of twelve, and so the formula guides the choice only
where the question leaves the size open. The formula assumes groups of equal
size, and an estimate of ρ from a pilot is imprecise, so it is safer to plan
with a high value.

Where the question allows, the dependence can be avoided altogether by using
one live subject among scripted co-agents. Each episode then remains an
independent replicate, and the number and behaviour of the other agents can be
varied cleanly. Free interaction among live agents is best kept for questions
about what emerges in groups.

Batches and dates are a further source of dependence, because developers
change how models are served without notice. Experimental economists have long
treated the session as a source of correlation (Fréchette 2012), and
ecologists intersperse treatments in space and time for the same reason. A
study should likewise randomise the order of conditions within each batch of
calls, avoid running one condition on a different day from another, and record
the batch and date of every episode.

## 34. Statistical models

The methods in this section are established in econometrics and psychology and
have been carried over to language models with little testing. We point to
them without teaching them.

The inter-AI studies we read had only a handful of models and of prompt
versions. Methods that estimate variation across *clusters* (groups of related
observations, here models or prompt versions) need many clusters, and with few
of them the usual adjustments to standard errors can be too small or too
large. An econometric review concludes that "no method yields reliable
inferences in every case" (MacKinnon 2026, preprint). It helps to ask whether
the cluster was the unit of assignment. Where conditions are randomised by
episode within each model, each model can be analysed alone with ordinary
methods and the results reported model by model. The difficulty then arises
only for claims across models or across prompt versions, which are best made
descriptively, by stating how many of the models showed the effect and how
much it varied.

For a differential claim, one simple route from design to estimate is the
following, which we offer as a default and not as the only sound analysis. The
outcome is defined as the executed act, and the recipient is randomised within
each prompt version and each batch. The difference in rates between the two
arms is then computed for each prompt version, and the differences are
averaged with stated weights. If the claim concerns only the versions used,
the interval for the average comes from the sampling error within each
version. If it concerns the versions that the procedure of Section 5 could
produce, the differences themselves are the sample, and the interval comes
from their spread across versions, which with few versions will be wide.

Where there are enough prompt versions to treat them as a random factor, that
is, as a sample from a larger set, a mixed model is appropriate, and
psychologists have taken two positions on how to specify it. Barr et al.
(2013) advised the fullest random-effects structure that the design allows.
Matuschek et al. (2017) showed that this "can lead to a significant loss of
power" and advised selecting a structure that the data support. We suggest
choosing the structure that the design justifies and fixing in advance the
rule for simplifying it if the model fails to fit.

The scale on which an effect is expressed also matters. A difference between
two arms can be expressed as a difference in rates or as an odds ratio (the
ratio of the odds of the outcome in the two arms), and the two can disagree
about which model shows the larger effect when the rates in the comparison arm
differ. Both should therefore be reported, with the comparison-arm rate for
each model. Arms are best compared within a model, and comparisons of levels
across models call for caution, since models differ in how well they follow
the scenario. At a floor or ceiling an arm has no variance and ordinary
logistic regression can fail. The counts should then be reported with an
interval suited to such data, since no successes in ten episodes and none in
ten thousand support very different upper bounds.

Because experiments on language models are cheap, a study can run many
analyses. Caviola et al. (2026) observe that preregistration "is much less
constraining when AI experiments are cheap to run and many variants can be
explored beforehand". They suggest multiverse and specification-curve
analyses, which report the result under every reasonable set of analytic
choices (Steegen et al. 2016; Simonsohn et al. 2020) and which for language
models can extend to prompts and models. We add that a report should disclose
how many pilots preceded the registered design, and we suggest piloting on
prompt versions, or on a model, that the registered study will not use.

Finally, a design in which several subject models each meet several recipient
models can be analysed with the social relations model from interpersonal
psychology, for which Kluger et al. (2025) give a tutorial. This model
separates how much a subject gives to everyone, how much a recipient receives
from everyone, and what is specific to the pair. A preference for one's own
family is a claim about the pair, and it can be assessed only once the other
two components have been removed.

## 35. Outcomes coded by language models

Reading every transcript is rarely feasible, so a language model is often used
to code the outcomes. The codes contain errors, and using them directly "leads
to substantial bias and invalid confidence intervals, even with high surrogate
accuracy of 80–90%" (Egami et al. 2023). Two statistical methods correct for
this by combining the model's codes with human codes on a random subsample,
namely design-based supervised learning (Egami et al. 2023) and
prediction-powered inference (Angelopoulos et al. 2023). Both have limits that
apply here. They require the human-coded items to be a random sample with
known probabilities. Prediction-powered inference also assumes independent
observations. In one application to video frames nested within television
broadcasts, intervals that ignored the nesting contained the true value in 25%
to 54% of simulated samples where 95% was intended, and a cluster-robust
version restored the intended rate (Broska & Howes 2026, preprint). Episodes
nested within prompt versions or groups have the same structure, although we
know of no study that has tested the method on them. In addition, with few
human codes the correction can add noise. For one such method, the corrected
estimate of a mean is less precise than the human codes alone unless the
correlation between the model's codes and the human codes exceeds a threshold,
which is about 0.1 with 100 human-coded items (Mani et al. 2026).

One further risk deserves attention in inter-AI work. A coding model may err
differently by condition. It may, for instance, read an identical action as
kinder when the recipient is an AI system, or judge transcripts from its own
family more leniently. The coder should therefore be kept blind to the
condition where the transcript allows, the human-coded subsample should be
drawn within each arm, and agreement between human and model coders should be
reported, and any correction applied, by arm. Where an outcome can be scored
from the state of the environment (Section 6), no coder is needed.
