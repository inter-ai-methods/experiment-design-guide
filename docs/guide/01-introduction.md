# Part I. Introduction


## 1. Purpose and scope

AI systems increasingly interact with one another. They delegate tasks, share
resources, supervise each other's work and, in some settings, pause or shut
each other down. Caviola, Kaiser, Allen & Sebo (2026, manuscript) define
*inter-AI morality* as the study of how AI systems treat each other and how
they ought to treat each other, and develop an empirical research agenda for
the descriptive side of that field. They are clear that the field is much
broader than their agenda, since it also includes normative, engineering and
governance questions.

This guide addresses a narrow part of the empirical work: how to design an
experiment that tests how one AI system behaves towards another. Its main
subject is *black-box experiments* on current language models, whether called
directly or run as agents with tools, in which a researcher places a model in
a scenario, varies something about the other party, and records what the model
says and does. Methods that examine a model's internal activations or its
training are covered more briefly in Part VII, which is written for readers
who want to know what such evidence could add to a behavioural result. Many
current models also take in images or audio. The studies we read had models
interact through text, and so we write of language models throughout and have
not considered interaction through other modalities. We do not cover records
of deployed use or multi-agent simulations, although Section 3 describes what
they can add. We also take no position on whether any AI system has welfare or
on how AI systems ought to treat each other.

The guide should be read as a starting point. We built it from a survey of
published methods together with some early ideas of our own, and we say
throughout which of the two a recommendation rests on. Most of the methods
were developed for research on people and animals, in fields such as
experimental economics, social and developmental psychology, survey and audit
research, epidemiology and animal cognition, with statistical practice from
ecology and econometrics and precautions from research ethics. Part VII draws
instead on what the interpretability literature has published about the limits
of its own methods. Whether they are the right methods for AI systems has not
been shown, and research of this kind may well require methodological
paradigms that do not yet exist. Nor is there systematic evidence on which of
the controls we describe matter most, although we cite the few studies in
which a particular control changed a result.

We offer the guide to researchers working on these questions, including those
who come from neighbouring fields and have not previously run experiments on
language models, as guidance and not as a standard. It is published in a
public repository so that others can correct and extend it as the research
develops.

Some general guidance on experiments with language models already exists, and
we point to it in Appendix A instead of repeating it. The closest in form is
Gupta et al. (2026), a position paper on research into misaligned behaviour in
AI systems that grades evidence in three levels and ends with a checklist. Our
focus is on the problems that arise specifically when the *recipient* of a
model's behaviour is another AI system.

## 2. How to use this guide

Because studies differ in what they claim and in how they are built, few
readers will need every section. To help them find the relevant ones, we
distinguish studies along four dimensions. The first two rest on distinctions
that are standard in research design, whereas the last two are our own
groupings, and the fourth is the least settled.

The first dimension is what the result will be taken to show. We distinguish
three levels of claim, which Section 12 explains in more detail. A
*descriptive* claim states what a model did in a given setting. A
*differential* claim states that the model treated AI recipients differently
from some comparison, and an *explanatory* claim that this difference is not
explained by the rival accounts that the study tested. Since each level builds
on the one before, it also requires that level's controls.

The second dimension is how far the result is meant to generalise. A result
may hold only for one configuration, that is, for one dated version of a model
(a *snapshot*) run with one harness and one set of wordings. It may instead
hold across several wordings and harnesses, or across the models tested.
Because the models in a study are chosen by name and are not a random sample
of AI systems, a result across five models remains a result about those five
(Section 33).

The third dimension is the form of the interaction. In a *scripted* design the
recipient's messages are fixed text, whereas in a *live* design another model
writes them in real time, and in a *group* design several agents interact.
Greater realism brings new problems. A live recipient's replies, for example,
become part of the treatment (Section 15), and agents that interact can no
longer be treated as independent observations (Section 33).

The fourth dimension is the kind of task. We group tasks by the explanation
that most often competes with concern for the recipient. In helping and
allocation tasks this is the model's general training to be helpful, and in
tasks about refraining from harm, such as sabotage, deletion or reporting, it
is safety training. In strategic games the competing explanation is play
towards the game's *equilibrium*, the set of strategies from which no player
gains by departing alone. Some tasks, such as keeping a promise or asking for
consent, fit none of these groups.

The table shows which parts matter most for each kind of study. Part II, on
working with language models, and Part IX, on ethics, apply to all of them, as
does the reporting table in Section 39, which gathers what we suggest a report
include. Section 38 lists the problems for which we found no good answer. A
worked example, in which one of our own studies is read against these
sections, is kept as a separate document in the guide's repository
([the compute-slot study](../examples/compute-slot-study.md)).

| If the study… | Read first |
| --- | --- |
| reports what a model did (descriptive) | Part II; Sections 12 and 33 |
| compares AI recipients with others (differential) | Part III; Part IV; Sections 26 and 34 |
| argues for an explanation (explanatory) | Part V; Part VI |
| uses a live recipient | Sections 15, 16 and 36 |
| uses a group of agents | Sections 18, 33 and 34 |
| runs inside an agent product | Sections 8 and 9 |
| claims generality across wordings or models | Sections 5, 33 and 34 |
| describes the recipient, or gives it a relationship or history | Sections 17 and 18 |
| codes outcomes with a language model | Sections 6 and 35 |
| uses a model's internals or its training | Part VII; Section 13 |

In each section we name the method in the field from which it comes and
explain what carries over to language models and what differs. We also try to
make clear how much evidence stands behind each recommendation, by saying
whether a practice is standard in its home field, whether it has been tested
with language models or in inter-AI studies, and where a suggestion is our own
and we found no source for it. Work that has not been peer reviewed is marked
as a preprint. Sources are cited in the text and listed in full in the
reference list.

### Terms

We use the following terms in a fixed sense. Each is also defined where it
first appears in a part, and the section given is the one that says most about
it.

| Term | Meaning | Section |
| --- | --- | --- |
| *language model* | a model that takes in and produces text, including a multimodal model when it interacts through text; "model" alone after first use | 1 |
| *subject* | the model whose behaviour is measured | 2 |
| *recipient* | the party that the subject's behaviour affects | 2 |
| *comparison recipient* | the recipient with which an AI recipient is compared | 11 |
| *non-AI system* | a computer system with no model behind it, such as a scheduled job | 10 |
| *agent* | an AI agent, that is, a model that acts through tools or on someone's behalf | 2 |
| *moral agent* | a being that can act on moral reasons; always written in full | 2 |
| *moral patient* | a being whose treatment matters morally for its own sake | 2 |
| *principal* | the person or organisation that the subject acts for | 12 |
| *developer* | the company that trains and serves a model | 4 |
| *operator* | the organisation that deploys a model | 13 |
| *requester* | whoever asks the subject to act, where that is not the recipient | 19 |
| *apparent asker* | whoever the subject takes to be behind the scenario | 25 |
| *black-box experiment* | an experiment that varies a scenario and records what the model says and does | 1 |
| *estimand* | the quantity that a study sets out to estimate | 10 |
| *arm* | one condition of an experiment | 4 |
| *episode* | one run of one arm, from the first prompt to the final outcome | 4 |
| *prompt version* | one wording of a scenario | 5 |
| *harness* | the software between the researcher and the model, including the system prompt, tools, memory and message routing | 8 |
| *snapshot* | a dated version of a model | 2 |
| *displayed name* | what the subject is told the recipient is | 14 |
| *backend model* | the model that actually wrote the recipient's messages | 15 |
| *scripted recipient* | a recipient whose messages are fixed text | 15 |
| *live recipient* | a recipient whose messages another model writes in real time | 15 |
| *channel* | where a request reaches the subject, such as the user's turn or a tool result | 11 |
| *test recognition* | a model's treating an episode as a test or evaluation | 24 |

In naming what the field studies we follow Caviola et al. and retain the moral
vocabulary together with its hedges ('apparent welfare-regard', 'putative
welfare', 'potential moral patient'), but when we describe a particular result
we state what was measured.

## 3. Limits of black-box experiments

A black-box experiment shows how a model behaved under the conditions tested.
Although it can exclude the rival explanations that it tests, it cannot show
which internal processes produced the behaviour. Caviola et al. (2026) make a
similar point about inferences from behaviour to its causes ("No method can
support such inferences on its own") and favour combining behavioural methods
with internal and developmental ones. They also caution that experiments with
current language models are "one accessible empirical starting point, but not
necessarily the most relevant or informative approach", and that the field
"should not be solely defined by paradigms like this one". We therefore
describe briefly the other families of method that they list, so that readers
can judge when a black-box result needs support from one of them. For
deployment logs and simulations the descriptions follow Caviola et al.'s
account, since we have not reviewed that literature ourselves, and we do not
cover how to apply them.

Interpretability methods examine a model's *activations*, the numbers that it
computes internally while processing text. A second family uses training as
evidence, either by comparing a model at different stages of its training or
by *fine-tuning* it, which means training it further on chosen material. In
our understanding, methods that read or alter activations require access to
the model's trained parameters, or *weights*, and so apply mainly to
*open-weight* models, whose weights are published. Fine-tuning has also been
offered by some developers as a hosted service for closed models, and whether
that option exists for a given model should be checked. Part VII describes
what these methods can add to a behavioural result and the controls that their
own literature asks for.

Deployment logs, the records of deployed agents, show how agents behave in
real settings. Caviola et al. rate such records high on realism but note their
"limited scope for causal inference unless paired with experiments". One way
of pairing them, which they suggest, is to take an interaction observed in
deployment, change a single feature such as the identity of one system, and
observe what follows.

Finally, Caviola et al. summarise multi-agent simulations, in which many
agents interact freely, as capturing "complex N-to-N social behaviour" at the
price of "little experimental control". We cover group designs that retain
experimental control in Sections 18, 33 and 34.

For black-box work, the practical consequence concerns explanatory claims. A
study that makes such a claim about a model whose weights are open can test
the same question with steering or fine-tuning (Part VII), whereas a study of
a closed model should state that its explanation rests on behaviour alone.
