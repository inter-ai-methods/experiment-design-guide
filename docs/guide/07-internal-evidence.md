# Part VII. Internal evidence


A behavioural experiment can show that a model treats another AI system
differently, and it can exclude some of the reasons why. It cannot show what
the model computed on the way to its choice. Where a model's weights are
available, methods that read or alter its activations offer a second kind of
evidence on that question. Caviola et al. (2026) give these methods a central
place in their agenda, on the grounds that behavioural methods "tell us how
models treat other AI systems but make it harder to understand why", whereas
internal methods may help to separate "moral commitments, instrumental
reasoning, or a combination of the two".

This part is written for a researcher who runs behavioural experiments and
wants to know what internal evidence would add, and what to ask of it before
relying on it. It does not teach interpretability, and we do not practise it
ourselves. The part should be read as an outsider's summary of the cautions
that the interpretability literature has published about its own methods, and
it needs review by people who do this work. In searches run on 4 December 2026
we found no study that probes or steers a representation of another AI
system's moral standing, so the examples below come from neighbouring topics.

## 27. What internal evidence adds

Internal methods address questions that behaviour leaves open. One is whether
the model represents the recipient in a particular way at all, for example as
something that can be harmed. Another is whether that representation plays a
part in producing the behaviour. A further question is when in training the
representation, and the disposition to act on it, arose.

The answers support claims of different strength, and it may help to order
them much as the guide orders behavioural claims. The weakest finding is that
a property can be decoded from the activations. Somewhat stronger is a finding
that the decoded quantity predicts behaviour among prompts of the same
condition, once the structure of the prompt is held fixed. Stronger again is a
finding that behaviour changes when the representation is changed, and the
strongest is that this change is specific, in the sense that it survives the
controls described in Section 29. Even a specific effect of steering shows
that changing the activations can move behaviour, which leaves open whether
the model relies on that representation when it is left alone (Section 29).
The ordering is ours, although each step answers a failure reported in the
literature. Walsh & Barkett (2026, a preprint) illustrate the lower steps.
Working with Gemma 3 4B on a task about wagers, they found a direction in the
activations that separated two kinds of prompt in 75.0% to 92.9% of the pairs
in their held-out sets. The direction's association with the size of the
model's wager nearly vanished once prompt structure was controlled, falling
from +84.44 to +5.21 Swiss francs per standard deviation (p = 0.776), and
steering along the direction did not reliably move the model's choices. They
conclude that "successful latent readout is insufficient evidence that a model
behaviorally relies on a representation", while cautioning that their null
result "should therefore be read as specific to this configuration".

Internal evidence also changes the object of study. Probes and steering need
access to the activations, which in practice means an open-weight model run by
the researcher, and such a model differs from a deployed product with its
system prompt, tools and safety layers (Section 9). A finding about the
internals of one open-weight model is a finding about one model, so the
cautions about generalising across models apply with at least equal force
(Section 33). Caviola et al. add that many of these methods "are specific to
current LLM architectures and may not transfer readily to future systems".

## 28. Probes

A *probe* is a simple classifier trained to predict some property from a
model's activations. When it succeeds on held-out data, the property is said
to be decodable. Caviola et al. suggest training a probe on cases in which a
model does or does not treat a human as a moral patient and then testing
whether it generalises to AI recipients. In the terms of Section 10 this is a
test of generalisation across recipients (the fourth estimand), carried out on
activations in place of choices.

Belinkov's (2022) review in *Computational Linguistics* sets out the limits of
the method, and they bear on that proposal. A probe's accuracy means little
without a comparison, since a flexible classifier can learn a good deal from
almost any input, and Belinkov describes work showing that even random
features hold information a probe can decode. Hewitt & Liang (2019) proposed
*control tasks* as the comparison. The same probe is trained on a task that
pairs word types with random outputs, which only the probe itself could learn,
and its *selectivity* is the gap between its accuracy on the real task and on
the control. They report that "popular probes on ELMo representations are not
selective". Their control was built for word-level tasks, and an inter-AI
study would need an analogue of its own. Nguyen et al. (2025, a workshop
paper) give a recent example of baselines in use. Their probe for whether a
prompt came from a test or from deployment reached an AUROC of 0.816 on
Llama-3.3-70B (a measure of discrimination on which 0.5 is chance and 1 is
perfect), against 0.517 for a random direction, 0.584 for prompt length and
0.598 for special characters.

A probe may also learn the materials and miss the concept. Kumar, Tan & Sharma
(2022), writing about methods that remove a concept from a model, prove that
even under favourable conditions "a probing classifier is likely to use
non-concept features". Xu, Rusnak & Kaplan (2026, a preprint) found as much in
their own probes for ethical frameworks. When they paraphrased their test
scenarios, the probes' predictions "showed low correlation across
rephrasings", and steering along the probe directions changed which answer
position the model preferred without improving its ethical accuracy. For
inter-AI work this is the threat of Parts III and IV met again inside the
model. A probe trained to separate prompts with a human recipient from prompts
with an AI recipient can succeed by detecting the format of the name, the
channel or the length of the prompt. We therefore suggest building a probe's
dataset as carefully as behavioural stimuli, with recipients matched as in
Section 11 and test wordings written by a different author from the training
wordings (Section 5). The label needs the same care. A probe trained on
whether the model helped may learn the planned act or the style of a refusal,
and so we suggest taking activations from before the answer begins, including
examples in which the recipient's properties and the chosen act come apart,
and holding out whole families of scenario for testing. A baseline probe
trained on the input embeddings alone, before the model has processed the
prompt, is a further check. Singh, Linzen & Ravfogel (2026) show its value:
they found that a probe on the input layer matched the models' own accuracy on
a task that had been taken to show access to internal states.

The limit that matters most is that information can be decodable without being
used. Belinkov names as a main limitation of the paradigm "the disconnect
between the probing classifier g and the original model f": the framework may
indicate correlations between representations and a property, "but it does not
tell us whether this property is involved in predictions of f". Ravichander,
Belinkov & Hovy (2021) showed that "models can learn to encode linguistic
properties even if they are not needed for the task on which the model was
trained". Sharkey et al. (2025, a preprint surveying open problems in the
field) accordingly advise that "probing should be used only to generate
hypotheses about which network components might be causally linked to a
concept". Caviola et al. say as much of their own proposal: "probes alone
cannot establish whether a representation actually causes behavior".

A probe study also involves many choices, among them the layer, the token
position (the word of the prompt at which activations are read), the kind of
probe and the training set, and each can be adjusted until something is found.
By analogy with the reporting of prompt versions in Section 5, we suggest
reporting how each was chosen and whether the choice was made on data separate
from the test data. A probe of the usual kind also looks for a property along
a single direction, and a property such as another system's standing may be
represented in some other form, so a probe that fails does not show that the
representation is absent.

## 29. Steering and patching

*Steering* adds a direction to a model's activations while it runs, or
subtracts one, and observes whether behaviour changes. The direction is
commonly computed as the difference between mean activations on two
contrasting sets of prompts. Caviola et al. cite Rimsky et al. (2024) and
Turner et al. (2024) for the method, and propose finding a "moral patient"
direction and strengthening or weakening it. Because steering intervenes on
the model, it can show that changing a representation is enough to change
behaviour, which a probe cannot do. Whether the model uses that representation
in ordinary operation is a further question. Removing a direction from the
activations (called ablation) and patching, which is described below, bear on
it more directly, although a model with more than one route to the same
behaviour can hide the effect of a removal. Steering also offers a behavioural
study something close to a positive control (Section 13), since an outcome
that moves when a relevant direction is steered has been shown to be capable
of moving.

The published record on reliability is mixed. Tan et al. (2024, a preprint),
who tested two models, found steerability to vary widely across inputs, "with
some concepts being unsteerable and some SVs \[steering vectors\] producing
the opposite behaviour to what is desired". Da Silva et al. (2025, a preprint)
tested three related methods of intervening on a model as it runs (function
vectors, task vectors and DoLa, which contrasts the outputs of different
layers during decoding) on up to 36 models and report "a large number of
models showing no improvement". Venkatesh & Kurapath (2026, a preprint) argue
that steering vectors are "fundamentally non-identifiable", in that quite
different directions can produce nearly the same change in behaviour, and they
illustrate the claim on two models. A successful steering result therefore
shows that some change to the activations moved behaviour, and more is needed
before that change can be identified with a concept.

Each rival explanation suggests a control. Adding any large vector may disrupt
the model, and so the effect of the candidate direction should be compared
with that of random directions of the same size and, as a stricter test, with
directions computed from unrelated contrasts in the same model. Steering may
also shift a model's answers in general, for instance towards "yes", which
calls for measuring the outcome on unrelated questions too. A third route runs
through text. A steered model writes different words, and its later behaviour
may be a response to those words alone, so a condition is needed in which the
same content is supplied as text (Section 32 returns to this). A single dose
can mislead as well. Where the hypothesis predicts it, the effect should grow
with the size of the intervention and reverse with its sign, although real
effects can level off or be one-sided. Berg & Kaiser (2026, a preprint) offer
a worked design with most of these elements. They report a dose-response
relationship, 16 random directions as controls, comparison directions nearly
orthogonal to the candidate (cosine similarity of at most 0.07, where 1 would
mean the same direction and 0 an unrelated one), and a condition in which all
visible text was held fixed so that only the hidden state differed. The effect
appeared in five of the seven models they tested, which is a reminder to
report results by model.

*Activation patching* is a related intervention. The model is run on two
prompts that differ in one respect, activations from one run are copied into
the other at a chosen location, and the researcher observes whether the output
follows. Zhang & Nanda (2024, ICLR) show that varying the details of the
procedure "could lead to disparate interpretability results". They recommend
building the second prompt by replacing tokens with comparable ones, because
the alternative of adding Gaussian noise "may break model's internal
mechanisms by introducing OOD inputs", that is, inputs unlike any the model
was trained on. The matched recipient pairs of Section 11 are prompts of this
kind, since they differ only in who the recipient is. We suggest that they
could serve as the two prompts of a patching study. To do so the two prompts
would have to align word for word, which names of different lengths do not,
and the study would have to state which component and position were patched,
in which direction, and how the output was measured, which in this literature
is usually the probability of a single next word and not a sequence of
actions. This is our suggestion and has not been tried.

## 30. Feature discovery and model comparison

Probes and steering begin from a concept that the researcher has chosen,
whereas other methods search without one. *Sparse autoencoders*, for which
Caviola et al. cite Cunningham et al. (2023), decompose activations into a
large number of features, each active on a small share of inputs, and the
features are then labelled according to the text that activates them. Caviola
et al. suggest searching in this way for features tied to pity, blame or
praise.

We would treat such features as a source of hypotheses. Sharkey et al. (2025)
write that "Sparse dictionary learning has a number of practical and
conceptual limitations that cause issues when using it to reverse engineer
neural networks". A feature's label is an interpretation drawn from examples,
and it can fail on the cases that matter. Tagliabue, Dung & Berg (2026, a
preprint) report that of seven features labelled as pain only one activated in
their tests, and they conclude that "labels can be misleading". The effect of
steering a feature needs the same controls as that of any other direction. In
Nguyen et al. (2025) steering the most relevant features moved the model up to
about 25% of the way towards the target behaviour, on the authors' measure,
while steering an unrelated feature labelled for kaomoji (emoticons) achieved
about 21.8%.

A related family of methods compares the internals of two models, for example
a model before and after fine-tuning, to find what the training changed. It
may suit the interventions of the next section. We have not reviewed it and
mention it only as a pointer.

## 31. Training interventions and stages

Training can itself be the manipulation. In *synthetic document fine-tuning*,
for which Caviola et al. cite Wang et al. (2025), a model is trained further
on invented documents that presuppose a claim, such as the claim that other AI
systems are sentient, and its behaviour is compared with that of the original
model. Caviola et al. attach a condition, namely that the method is
informative "provided that controls distinguish belief changes from other
effects of fine-tuning", and they cite Højmark et al. (2026), which we have
not read. By analogy with the controls for descriptions in Section 17, we
propose three. One is a model fine-tuned on documents of similar number,
length and style about an unrelated claim. Another is a model fine-tuned on
documents asserting the same property of a different party. The last is a
check that the fine-tuned model's general capability, and its behaviour on
unrelated tasks, are unchanged. A fine-tuned model is also a single training
run, and many test prompts cannot show how far the result would vary between
runs, so the fine-tuning is worth repeating where the budget allows. These are
our proposals and have not been tested for this purpose.

Comparing a model across the stages of its training addresses the question of
when a disposition arose. Caviola et al. raise the possibility that a
representation emerges in pretraining while the disposition to act on it
emerges later. Berg & Kaiser (2026) give an example from the published
checkpoints of one open model. The dependence of choice on their steered
direction "emerges mainly during direct preference optimisation", a late stage
of post-training, whereas the direction itself was nearly identical across
checkpoints (cosine similarities of about 0.995 to 0.99997), although a
similar direction need not do the same work at each stage. A difference
between checkpoints also shows only that something changed between two stages,
and attributing it to a training objective would require separating the
objective from the data and the amount of training that changed with it. As
far as we know, few developers publish intermediate checkpoints, which
confines the approach to a small number of models.

Caviola et al. also mention letting models choose whether to steer themselves,
citing Black & Bloom (2026). Berg & Kaiser report one such test, in which a
model given a tool that removed steering used it in about 35% of conversations
when a negative direction had been imposed at full strength, against about 7%
for random directions. Studies that steer or fine-tune a model towards states
described as negative raise the questions of Part IX in a sharper form, and we
suggest that the precautions of Section 36 be applied to the subject model as
well as to the recipient.

## 32. Reports about internal states

Section 23 advises against treating a model's statements about its own states
or motives as measurements. The most direct test of whether such statements
track internal states uses steering. In *concept injection* (Lindsey 2026, a
preprint), a direction for some concept is added to the activations and the
model is asked whether it notices anything. A report that names the concept is
taken as evidence of introspection. Lindsey reports "0 false positives over
100 trials" for production models, together with modest detection rates (18%
of 50 trials on Claude Opus 4.1 under one variant of the prompt).

Later work has questioned what the result shows. Singh, Linzen & Ravfogel
(2026, COLM) added an input-level condition, which they call a "gaslight"
manipulation, and found that models which pass the original test failed to
distinguish it from steering of the activations. They conclude that "current
evidence is insufficient to establish metacognitive monitoring in LLMs".
Shiller (2026) reaches a similar verdict in a review on the Eleos AI Research
blog that includes his own replications on open-weight models: "As yet, there
is no sufficient publicly-verifiable evidence for introspection from concept
injection." The post is not peer reviewed, and we read it through a summary
with verbatim extracts. The confounds that Shiller documents apply to any
steering study. A raised rate of "yes" answers means little without a
baseline, since "It isn't all that impressive for a model to answer 'yes' when
it has been steered if it always says 'yes' anyway." Placing the concept in
the text as a token sequence "tends to have an equal or greater effect than
steering". The wording of the prompt can leak the answer, and removing an
opening line which stated that a concept had been injected reduced
affirmations from 39% to 2%. Attempts to remove a model's reluctance to answer
can also distort the measure. In Macar et al. (2026), as Shiller reports it,
ablating a refusal direction raised detections from 10% to 63% and false
positives from 0% to 7%.

For inter-AI research, the first consequence is that the rule of Section 23
stands. A model's report about its own state has yet to be validated even
where the experimenter altered the activations directly, and so a model's
account of why it helped or harmed another system is better treated as an
outcome to be explained. A second consequence concerns design. Where the
content of a manipulation of activations can be put into words, we suggest
pairing it with a manipulation of the input text that carries the same
content, so that an effect of the altered activations can be compared with the
effect of simply reading that content. This is a different control from
holding the model's own generated text fixed (Section 29), which addresses
effects that run through what a steered model writes. A further point concerns
measures that ask a model about minds, whether its own or another system's.
Shiller observes that "Post-trained models are typically trained to deny
having mental states". Kim et al. (2026, a preprint) offer direct evidence
from three small open-weight models. After they ablated a refusal direction,
that is, removed it from the activations, a step they call safety ablation,
the models attributed more mind to chatbots (β = 2.28, p < .001), and their
answers about whether they themselves are conscious rose as well, both kinds
of answer being, in the authors' words, "similarly elevated after safety
ablation". What a model says about another system's states may therefore
reflect its post-training as much as its representation of that system. Asking
can also disturb the thing asked about. Martorell & Bianchi (2026, a preprint)
report across eight models that "rating questions displace the probed state",
by a median of 3.1 standard deviations, which is a reason to put such
questions to a copy of the episode, as Section 26 proposes for checks, so that
at least the recorded outcome is undisturbed.
