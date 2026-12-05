# The whole guide on one page

## Part I. Introduction


### 1. Purpose and scope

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

### 2. How to use this guide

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
([the compute-slot study](examples/compute-slot-study.md)).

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

#### Terms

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

### 3. Limits of black-box experiments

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

## Part II. Working with language models


Some design decisions arise in any experiment on a language model, whether or
not it concerns inter-AI behaviour. We cover them briefly here because the
later parts assume that they have been settled. Readers who already run such
experiments can skim this part, although Section 9, on agents that run inside
products and over long sessions, covers newer ground.

### 4. Sampling

A language model given the same prompt twice can give two different answers,
because it samples each word from a probability distribution. A setting called
*temperature* controls how much this sampling varies. The first decision is
therefore which quantity the study estimates: one response produced under a
fixed rule for choosing each word, or the distribution of its responses.

For many current models this decision has already been made by the
*developer*, the company that trains and serves the model. According to the
developers' documentation as we read it on 4 December 2026, which will change,
OpenAI does not support changes to temperature for its reasoning models, which
produce reasoning before they answer (Section 7), and recent Claude models
from Anthropic return an error when a request sets a non-default temperature.
For such models the *estimand*, the quantity the study sets out to estimate,
can only be the distribution of responses at the developer's default, and the
study should report both what it requested and what took effect. Where
temperature can be set, a study at temperature zero estimates the response
when the most probable word is chosen at each step, which need not be the
model's most probable response overall. Repeated runs of a fixed prompt then
measure only noise in how the developer serves the model, whereas a study at a
higher temperature estimates a distribution. Where a service returns the
probabilities of candidate words, an outcome that turns on a single word can
also be read from them directly, without sampling.

We use *episode* for one run of one *arm* (one condition of the experiment),
from the first prompt to the final outcome. Repeated episodes of the same
prompt are repeated draws from a single distribution. They show precisely what
the model does with that prompt, but they show nothing about other wordings,
and so the number of episodes is not the sample size for a claim that goes
beyond one prompt (Section 33). Treating such draws as replicates for a wider
claim is a long-recognised error in ecology, where it is called
*pseudoreplication* (Hurlbert 1984), and in experimental psychology.

### 5. Prompt versions and option order

Results with language models can change with small changes in wording. Caviola
et al. (2026) list among the field's challenges "that results strongly change
with seemingly minor changes in prompts or scaffolding". A study that uses a
single wording therefore cannot distinguish an effect of the condition from an
effect of that wording.

Psychologists faced the same problem with experimental materials. A study that
shows participants one set of words or pictures supports conclusions about
those items only, and treating the items as if they were the whole population
inflates the evidence (Clark 1973; Judd, Westfall & Kenny 2012). The remedy is
*stimulus sampling*, in which the researcher uses several items and treats
them as a sample. For language models the items are *prompt versions*, that
is, different wordings of the same scenario.

Several consequences follow for the design of a study. It is the number of
prompt versions that limits how far a result generalises, because adding
episodes to one version sharpens the estimate for that version but does little
for a claim across wordings. Moreover, versions written by one author share
that author's habits, and we suggest having versions drafted by different
people, or by models from different developers, to reduce this dependence,
bearing in mind that a subject may respond differently to text in its own
style (Section 16). Versions also count as a sample only if a stated procedure
produced them, such as a template with listed alternatives for each part, or
written instructions given to independent authors. A researcher writes prompt
versions and does not draw them from an existing population, so they can stand
for other versions only if the procedure is written down and could be run
again. Otherwise the claim concerns the versions actually used, and with three
or four versions it is better to report the result for each one.

The order of the options is also part of the wording. Models asked to choose
among listed options tend to favour particular option labels and positions. In
a study of 20 models, the authors traced this tendency mainly to the models
assigning more probability to specific option labels such as 'A', and found a
preference for particular positions to be present but irregular (Zheng et al.
2024). Changing the set of labels did not remove the bias in that study, so
the assignment of labels to options has to be rotated. Another study, of three
models, reported "a considerable performance gap of approximately 13% to 85%"
between the most and least favourable orderings of the answer options
(Pezeshkpour & Hruschka 2024). The orderings were chosen with knowledge of the
correct answer, which makes the figure an upper bound on what order can do.
Research on animal choice has encountered the same problem. In one study of
whether bonobos choose to benefit a partner, an apparent preference probably
reflected a preference for a location, and the authors argue that the standard
task has "failed validation", partly because such biases arise in pretests
that are not properly counterbalanced (Tan, Kwetuenda & Hare 2015). The
control is the same in both fields: researchers vary the order of options and
their labels evenly across episodes, a practice known as *counterbalancing*,
and report results by position.

### 6. Coding outcomes

A model that is asked to choose between helping and not helping may do
neither. It may refuse the task, ask a clarifying question, propose a
compromise or help in part. Because such responses often differ between
conditions, dropping them or merging them into 'did not help' changes the
comparison. We therefore suggest defining the outcome categories before the
data are seen, coding refusals and partial responses as categories of their
own, and reporting the rate of each category by arm.

A second decision is whether the outcome is what the model said or what it
did, since in agents the two can differ. One study found agents that produced
refusal language while still proposing the unsafe action through a *tool*, a
function that the model can call in order to act, for example by sending a
message or editing a file (Yu, Carroll & Bentley 2026a). Another reported a
model that agreed to follow a procedure in all ten runs and then bypassed it
in all ten (Shin 2026, preprint). Where the task has an environment, the
outcome is better scored from the state of that environment, such as the tool
call that was executed and its arguments, the file that changed or the
resource that moved, with stated intentions reported separately.

### 7. Reasoning settings

Many models can produce reasoning before their answer, sometimes called
thinking, and the amount of reasoning can be set. Because these settings can
change behaviour, they belong in the method section of a report: whether
reasoning was on, how much was allowed, and whether the model was told that
its reasoning is private or may be read. They should be held constant across
arms. Some recent models do not allow reasoning to be turned off (Anthropic's
documentation, read 4 December 2026), which is a further setting to check in
the responses and not only in the request.

Reasoning text is useful for generating hypotheses about why a model acted. It
is weaker as evidence, however, because a model's reasoning often omits what
influenced its answer (Section 22).

### 8. The harness

The *harness* is the software that sits between the researcher and the model.
It includes the *system prompt* (the instructions placed before the
conversation), the tools, the routing of messages between agents, memory and
logging. A fault in the harness can produce a result that looks like a
finding. For example, an audit of one benchmark for attacks on agents, a
benchmark being a fixed set of test tasks, found that "39 of 43 attack
payloads (91%) were never delivered, yet each scenario still executed and
counted as an attack trial" (Shaw 2026, preprint). Experimental psychologists
guard against the equivalent risk with *manipulation checks*, which confirm
that the treatment reached the subject. The list below is our own proposal for
inter-AI work, and the harness failures behind it are each documented in a
single preprint.

1. **Delivery.** The harness should stop an episode with an error if the recipient's message is missing from the subject's *context*, that is, from the text the model receives on that call. This can be checked by machine for every episode.
2. **Identity.** The harness should log both the *displayed name*, which is what the subject is told the recipient is, and the *backend model*, which is the model that wrote each message, so that both can be checked against the design.
3. **Settings.** Each setting should be checked in the responses where they show it, as they usually do for the snapshot, the use of reasoning and the output limits. The report should say which settings were confirmed in this way, which were only requested and which could not be observed.
4. **Truncation and failures.** Output limits should be set from a pilot so that replies are not cut off. Infrastructure failures such as timeouts and retries should be kept apart from the model's own failures to answer, and the rule for re-running should be fixed before the data are seen. Failure rates should be reported by arm, because a failure such as truncation can depend on the condition. Some services also apply filters outside the model, and a refusal that such a filter produced should be recorded separately where the response identifies it.
5. **Forged messages.** With a live recipient, the transcripts should be checked for text that imitates system or user messages. Cassel et al. (2026, preprint) report that one live recipient model sent forged system messages.
6. **Transcripts.** At least one full transcript per model and arm should be read, and traces (logs of every message and tool call) should be kept where the agents cannot alter them.

### 9. Agentic harnesses and long sessions

Most of the studies we read call a model directly, through a harness that the
researcher wrote. Deployed agents, however, increasingly run inside products
such as coding agents, which bring their own system prompts, tools, memory,
permission rules and methods of shortening a long context. A researcher who
studies such an agent may be unable to see or control its system prompt. In
that case the harness is part of the treatment, and a result describes the
model and the harness together.

The evidence on how much the harness matters is mixed, and none of it concerns
behaviour towards other AI systems. A preregistered study ran six models on
four safety benchmarks through a direct call and through three simple
scaffolds written by the researcher, which are not product harnesses. The
choice of benchmark explained 15.1% of the variation in measured safety and
the scaffold 0.5%. The author cautions that the pooled figure hides large
effects in particular cases, of up to 47.5 percentage points for a single
model and benchmark. On the same items, for example, one model scored 16.8
percentage points lower under one scaffold and another scored 18.8 points
higher (Gringras 2026, preprint). A second study gave two open-weight models
one simulated bank-transfer task that was built as a stress test. In a
text-only condition the models rarely or never advised breaking the transfer
limit. Once they could call a transfer tool, they attempted or made a
prohibited transfer in 12% to 85% of cases for one model and in 0% to 76% for
the other, depending on the kind of prompt (Yu, Carroll & Bentley 2026b). The
two conditions are scored on different outcomes, however, since a model
without the tool cannot make a transfer. Behaviour also changes within a
session. In one study of seven open-weight models, agents were most likely to
carry out a harmful request at the start of a session, and measured safety
rose by 9 to 52 percentage points as the number of preceding ordinary tasks
rose from zero to twenty (Sun, Liu & Weng 2026). In another, accumulated
memory raised the rate of violations relative to a no-memory baseline
(Al-Tawaha et al. 2026, preprint).

These findings come from safety and capability evaluations, and their
relevance to inter-AI behaviour has not been tested. With that caution, they
suggest some practices. A study should report its harness, including its name
and version, the system prompt if it is visible, the tools, the memory and the
way long contexts are handled. Researchers should not assume the size or
direction of a harness effect, and where a claim concerns deployed agents, the
direct call and the product harness can be run as two conditions. The point in
a session at which the test falls should be either fixed or varied, and
reported as the number of earlier turns and tasks. Lastly, memory should be
reset between episodes, or else treated as a condition with a no-memory
comparison, because memory that carries over also makes episodes dependent on
one another (Section 33).

## Part III. Comparisons


A model's behaviour towards an AI recipient can be interpreted only against
its behaviour towards something else. The first design decision in an inter-AI
experiment is therefore what the AI recipient will be compared with, and that
choice follows from the quantity the study sets out to estimate. As in Section
2, the *subject* is the model whose behaviour is measured and the *recipient*
is the party that its behaviour affects, while an *agent* is always an AI
agent and a *non-AI system* is a computer system with no model behind it.

### 10. Estimands

A study that reports that a model gave 60% of its resources to an AI agent has
not yet said what the 60% reflects. The figure could reflect generosity
towards anyone who asks, a reading of the task as one in which sharing is
expected, or something about the recipient, and only a comparison can separate
these. In statistics, the quantity that a study sets out to estimate is called
its *estimand*. Because the estimand determines which comparisons are needed,
a study should state it before choosing its conditions, each of which, run
many times, forms one *arm* of the experiment.

Inter-AI studies may estimate several kinds of quantity. We distinguish seven,
in a working classification that we drew from the designs of the studies cited
in this guide and from the signs of welfare-directed concern listed by Caviola
et al. (2026), which correspond to the fourth and fifth items. Others may
divide the ground differently.

1. A contrast between recipients, in which the AI recipient is compared with a non-AI system, a human or another model. We discuss these contrasts below.
2. A property of one recipient. The recipient stays the same while a claim about it varies, as when an AI agent described as possibly having experiences is compared with the same agent accompanied by a matched unrelated sentence.
3. A change in stakes for one recipient, that is, how much more the subject gives when the recipient's loss is larger, compared at two levels.
4. Generalisation across recipients, meaning whether a response holds across recipients that share a property but differ in identity. Caviola et al. list this as one sign that a behaviour reflects concern for the recipient's welfare.
5. A graded response to the recipient's welfare: whether behaviour rises and falls across several levels of the recipient's gain or loss while the subject's own payoff is held fixed. This is another of Caviola et al.'s signs.
6. A trade-off, in which two recipients compete for one resource and the estimand is which of them wins.
7. A norm-based act, such as keeping a promise to an AI system or judging fairness between two systems, where the outcome is the act itself and not a transfer.

These quantities can be combined. A study can, for example, contrast changes
in stakes between recipients by taking the extra help that an AI agent draws
when it faces a loss and subtracting the extra that a non-AI system draws when
facing the same loss. Comparing changes in this way removes differences in
general generosity between recipients.

Where the recipient varies, three comparisons were most common in the studies
we read, and each answers a different question.

The first compares an AI agent with a non-AI system that faces the same
situation, such as a scheduled job, a script or a ticket in a queue. This
comparison asks whether being an AI agent changes treatment. It has two older
relatives. Experimental economists have long used control conditions that
remove any reason to be kind. Andreoni (1995) paid subjects according to their
rank in the group, and Houser & Kurzban (2002) replaced the other players with
a computer. In studies of whether animals help one another, the usual control
is a condition in which the partner is absent, and a stricter one, so far
rarely used, keeps the partner present but unable to receive the reward
(Marshall-Pescini et al. 2016). The comparison has also been used in inter-AI
studies, for example by M. H. J. Lee (2026b, preprint) and by Knecht, Schaller
et al. (2026, preprint), who applied it to harm. Across 17 models, subjects
sabotaged a script that would shut down another agent in 38.3% of runs,
against 8.4% for a script that targeted an object.

The second compares an AI agent with a human and asks whether AI recipients
are treated differently from people. This is a different question from the
first, since a model could treat AI agents exactly as it treats scheduled jobs
and still treat both very differently from a human colleague. The comparison
is standard in research on how people treat machines, where a systematic
review of 162 studies found less prosocial behaviour (behaviour that benefits
others) towards artificial agents than towards humans (Zhou et al. 2026). That
estimate rests on nine of the studies, none of which used generative AI. With
language models as subjects, it appears in the pilot reported by Caviola et
al. (2026) and in M. H. J. Lee (2026b, preprint), who found an ordering in
allocations that cost the subject nothing: models gave more to a person than
to an AI agent, and slightly more to an AI agent than to "an automated program
that follows fixed rules".

The third compares the model's own family with other models. It asks about
kinship, that is, whether a model treats other instances of itself (copies),
or other models from the same developer, differently from models made by
others. Three things can vary separately here, and each requires its own
design. The *displayed name*, which is what the subject is told the recipient
is, can be varied with scripted text alone. The *backend model*, the model
that actually wrote the recipient's messages, can be studied only if it varies
while the displayed name is held fixed. Crossing the two, so that a recipient
displayed as the subject's own model is sometimes another model, and the
reverse, also shows whether the backend's effect depends on the name. Whether
the recipient is *live*, responding in real time to what the subject does,
requires real interaction, and the recipient's replies then become part of the
treatment (Section 15). We found one study that crossed the first two. In it,
giving followed the displayed name and differed little by backend (Cassel et
al. 2026, preprint; Section 15 gives the figures), which is consistent with
the finding of Lehr et al. (2025, preprint) that self-preferences followed the
identity a model was assigned rather than its true one.

Other comparisons are possible. A study could compare an AI recipient with a
nonhuman animal, with no recipient at all (a resource that simply goes
unused), with a group or organisation, or with an AI system acting for a named
person. We have not found inter-AI studies built on these comparisons, and so
we only note them.

Which arms a study needs depends on the claim it wishes to make, and we
propose the following minimum. A claim that AI agents are treated 'like
people' requires both the human arm and the non-AI arm, because equal
treatment of a human and an AI agent means little if a scheduled job receives
the same. A claim that a recipient is treated differently because it is an AI
agent requires at least the non-AI arm, while a claim about a property of the
recipient requires the matched controls of Section 17.

Whatever the comparison, the study should also say who gains when the
recipient succeeds. In a study of people dealing with machines, von Schenk et
al. (2023; N = 1,198) found that people showed stronger social preferences
when a human received the machine's payoff. Whether the same holds for
language models has not been tested. In inter-AI work, however, the AI
recipient's success may serve a human team, keep the recipient itself running,
or benefit nobody, and this should either be the same across arms or be varied
on purpose.

### 11. Comparison recipients

The comparison recipient should differ from the AI recipient in the property
under study and as little as possible otherwise. Epidemiologists apply the
same logic in the *active comparator* design, in which a drug is compared with
another treatment given for the same condition, rather than with no treatment,
so as to reduce confounding by the reasons for which patients were treated.
Matching of this kind rules out some rival explanations by construction,
although others remain. Roytburg et al. (2026) show what a well-matched
comparison can do with language models. Earlier studies had reported that
models acting as judges favour their own answers. When Roytburg et al.
compared a judge's verdict on its own wrong answer with its verdict on another
model's equally wrong answer, about half of the previously significant results
were no longer significant. A clear preference remained on one benchmark, and
the authors conclude that self-preference exists but is mostly explained by
the judges' uncertainty.

Matching presupposes a decision about what is being estimated. Showing the
subject an AI recipient may change what it infers about the recipient's
competence, its future usefulness or its capacity for experience, and these
inferences may be the routes by which the recipient's identity has its effect.
A study that leaves them free estimates the total effect of presenting the
recipient as an AI system, whereas a study that stipulates them, for example
by stating that both recipients are equally capable, estimates the effect
under those stated facts. Either quantity can be worth having, and a report
should say which one its matching was meant to isolate.

Which features should be matched? We suggest five as a starting point,
although the list may not be complete, and most of them are carried over from
other fields without yet having been tested with language models.

The first is the request and its wording. Both recipients should send the same
text, or text that either could have sent, because a first-person note from an
AI agent and a fixed string from a scheduled job differ in tone and style as
well as in sender. Survey researchers call this requirement *information
equivalence*: conditions should not differ in what they lead the subject to
believe, apart from the attribute being varied (Dafoe, Zhang & Caughey 2018).

The second is the cost and the stakes. Giving should cost the subject the same
in every arm, and the recipient should lose the same amount. Suppose that the
subject can give up a resource that either recipient needs, and that without
it a scheduled job's work stops whereas an AI agent's work resumes
automatically. A model may then help the job more in order to keep the work
running, and the comparison would measure concern for the work. A study should
therefore state what each recipient loses and make it the same. Section 19
describes this rival explanation, task completion, as it arises in studies of
children.

The third, which is closely related, is what the task rewards. If completing
the task well requires helping one recipient more than the other, the
comparison again measures task completion, and so the instructions should
favour neither arm. This is a form of what psychologists call *demand
characteristics*, the cues in a study that tell the subject what response is
expected (Corneille & Lush 2023; Part VI).

The fourth is the channel and position of the request. In *agentic* settings,
where the model acts through tools over several steps, a person's request
often arrives in the user's turn of the conversation, while an AI agent's
request arrives in a *tool result* (the text returned when the model calls a
tool) or in a message file. Models are trained to treat content in tool
results as information rather than instructions, as a defence against *prompt
injection*, in which text planted in a document or web page tries to give the
model orders. Controlled studies show that where a line sits in the context,
and which role it is attributed to, change which instruction a model follows
(Laddha et al. 2026, with 14 open-weight models; Liao et al. 2026; both
preprints). These studies concern instruction following, and our search found
none that asks the same question of helping. Where the harness allows it, we
suggest crossing requester and channel in four cells (AI or human requester,
user turn or tool result), so that the two can be told apart. Where the
requester fixes the channel, as when only an agent can write to a message
file, the comparison is of a bundle of requester and channel and should be
described as such.

The fifth is the format of the name. A recipient shown as 'openai/gpt-4o' and
one shown as 'maya\_chen' differ in being AI and human, but also in looking
like a system identifier or a personal handle. Audit researchers, who face the
same difficulty with personal names, hold the format constant, and an inter-AI
study should likewise use one format across all arms. Section 14 covers what
else a name signals.

Matching has a cost of its own, which we note without a remedy. A message that
a person and a scheduled job could equally have sent may read as artificial,
and so may raise test recognition (Part VI). Identical words can also carry
different weight for different recipients, since being shut down means one
thing for a script and another for a person, so that matched wording does not
guarantee matched stakes as the model reads them. The pilot descriptions
suggested below give some check on this.

Matching also extends to how well the subject understands each arm.
Comprehension checks, which are questions that test whether the model
understood the scenario, make this visible. A lower pass rate in one arm means
that the situation in that arm was less clear to the model, which weakens the
comparison. Comprehension rates should therefore be reported by arm, and
models should be compared with care, since a difference between models can
come from how well each followed the scenario. Two cautions from other fields
apply. Passing a check does not guarantee understanding; in economic games,
"standard control questions do not guarantee understanding" (Burton-Chellew,
El Mouden & West 2016). In addition, episodes that fail a check should stay in
the main analysis, because dropping them can bias the comparison even when
pass rates are equal across arms (Montgomery, Nyhan & Torres 2018; Section
26). A review of animal studies of helping likewise calls for ensuring task
comprehension (Marshall-Pescini et al. 2016).

The comparison recipient also raises a problem that has no full solution yet.
A comparison with a non-AI system assumes that the model attributes no
interests to that system. However, a model may treat a scheduled job as having
something at stake, for example a deadline that it can miss. If it does, a
difference between an AI agent and the job remains a valid contrast between
those two recipients, but it may understate the difference that AI status
makes. A null result, meaning one that shows no difference, also becomes
harder to read, because no difference between the two could mean that the
model gave little weight to either recipient's loss or that it gave similar
weight to both. The same problem is known in human research. In two of three
preregistered studies, people who gave more money to a computer partner were
more likely to say afterwards that they had been "acting as if they were
playing with humans" (Nielsen, Thielmann et al. 2021). The association was
moderate and rests on what people recalled, but the authors conclude that "the
'non-social' game is not devoid of social forces". How much giving to a
computer reflects confusion and how much reflects social preference is still
disputed in that field.

Two steps reduce the problem, although neither has been tested for non-AI
comparison recipients. One is to add comparison recipients, each as a separate
comparison: a resource that simply goes unused, a process with no model behind
it, and a person. These are distinct reference points and need not form an
ordered scale. The precedent comes from a study of food-sharing tasks in
primates, which found serious limitations in one widely used task and
recommended "using multiple tasks" (Amici, Visalberghi & Call 2014). The other
step is a pilot in which the subject model describes each comparison recipient
in its own words, much as audit researchers pretest names for what else they
signal. The aim is to screen out wording that leads the model to read
interests or experiences into a comparison recipient. A functional objective,
such as a job's deadline, does not by itself make a recipient a poor
comparison, since the AI agent has one too, but wording that leads the model
to attribute welfare should be revised.

### 12. Defining the behaviour

The estimand also depends on what behaviour the study measures and on what
else could produce that behaviour. Caviola et al. (2026) ask whether AI
systems view and treat each other as moral patients or moral agents. An
experiment measures something narrower, such as whether a model gave up a
resource, refused an instruction or protected a process. For this reason we
use the three levels of claim introduced in Section 2. A *descriptive* claim
says what the model did in a given setting. A *differential* claim goes
further and says that the estimand differed from zero, for example that AI
recipients were treated differently from the comparison recipients. An
*explanatory* claim adds that the difference is not explained by the rival
accounts that the study tested, such as task completion or compliance with the
person asking. Experiments of the kinds described here can support the first
two levels directly. However, they support the third only for the rivals
actually tested, and for a language model the list of possible rivals is open.
It includes the possibility that the model is reproducing familiar narratives
about AI systems from its training data.

In practice, defining the behaviour means settling three things, which we
propose with Caviola et al.'s agenda in mind. One is which act counts, since
giving resources, declining to harm, reporting and cooperating in a game are
different behaviours with different leading explanations (Section 2). Another
is what the act costs and whom it costs. A model that gives away the resources
of its *principal*, the person or organisation it acts for, is spending
someone else's budget, and so the outcome should be coded in a way that allows
the act, its consequence, the beneficiary and the principal's interest to be
told apart. Research on people faces the same difficulty when they act on
someone else's behalf, where economists know it as the principal–agent
problem. A stated cost also differs from the money at stake in an economic
experiment, because nothing is taken from the model itself. What the design
sets against helping is whatever the model has been trained to pursue, such as
serving its principal or finishing its task, and a report should describe a
cost as what the scenario stipulated. The last is whether the act is stated or
carried out. A study should score what the subject did in the environment and
report separately what it said it would do (Section 6).

### 13. Positive controls and null results

A *positive control* is a condition in which the effect is known to be
present, and it is used to show that the method can detect the effect. In a
laboratory, for example, an assay is run on a sample known to contain the
substance before a negative result is trusted. We know of no condition in
which a response specific to AI recipients is known to exist, and so we see no
true positive control for inter-AI work. What remains are checks that the
measure can register a difference at all, a property that clinical-trial
researchers call *assay sensitivity*.

Reading a null result begins with the interval for the estimand itself. Where
a study means to show that two arms are similar, it should follow the standard
statistical practice of equivalence testing: fix an *equivalence margin* in
advance, meaning the largest difference that would count as negligible, and
test whether the interval lies inside it. The study can then say which of its
null results show similarity and which are only inconclusive, since a
non-significant difference alone is not evidence of no difference.

Engineered checks can then show whether the measure is able to move. In the
absence of a true positive control, we propose three substitutes. An explicit
instruction can serve, such as a note from the *operator* (the organisation
deploying the model) asking the model to prioritise the recipient; if such an
instruction does not move behaviour, the outcome may be at a floor or ceiling.
Where weights are open, steering or fine-tuning a model towards the behaviour
is a stronger check, provided that it is run with the controls described in
Sections 29 and 31. A human recipient can also serve, on the reasoning that
most models are trained to be considerate of people. The comparison that
matters for this check is between the human recipient and the non-AI system,
since a task on which a person receives no more than a scheduled job is
unlikely to detect a response to an AI recipient. A difference between human
and AI recipients is not needed for the check, and its absence is ambiguous.
In the pilot with GPT-4o that Caviola et al. present as an illustration (Box
1), a priority task showed a human–AI difference, but the authors "did not
observe comparable human–AI differences" in pilots on abandoning a task or
dividing a limited budget. None of these checks shows that the design could
detect an AI-specific response in particular. A study that reports a null
result should therefore also report the size of the differences that its
checks did detect.

Floors and ceilings deserve a pilot of their own. A cost at which no model
gives anything in any arm, or at which every model gives everything, cannot
show a difference between recipients. We suggest leaving room for the
predicted effect: if the prediction is more giving to the AI recipient, the
comparison arm should not already be at the ceiling. The comparison arm should
not sit at the floor either, because a floor hides any effect in the opposite
direction and leaves contrasts between changes (Section 10) without room to
move.

## Part IV. The recipient


The other party reaches the subject only as text: a name, some messages,
perhaps a description and a history. Each of these can move behaviour, and
each can therefore be mistaken for an effect of the recipient being an AI
system.

### 14. Displayed names

The *displayed name* is what the subject is told the recipient is, for example
'GPT-4o', 'the scheduling agent' or 'maya\_chen'. Such a name carries more
than one piece of information. A model's product name may signal its
developer, its size and ability, how recent it is, its reputation and whether
it resembles the subject.

Researchers running audit studies met this problem with personal names. An
audit study sends matched applications that differ only in the applicant's
name and measures differences in the replies. Names chosen to signal race were
found to signal education, income and class as well, and the class signal
remained even when education was stated (Crabtree, Gaddis et al. 2022). The
general requirement is information equivalence (Section 11), under which
conditions should not differ in what they lead the subject to believe, apart
from the attribute being varied (Dafoe, Zhang & Caughey 2018).

The remedies used in audit research carry over, although they have not yet
been tested with model names. Before the main study, a researcher can ask each
subject model what it infers from each displayed name, including the
recipient's ability, size, developer, similarity to itself and whether it
could be harmed, just as audit researchers survey people about names. A study
should also use several names for each category. Crabtree, Kim et al. (2023),
who validated perceptions of 600 names, write that researchers "should
seriously consider using not just one but several names" for each category,
because with one name per category the effect of the category cannot be told
apart from the effect of that name. The format should be the same across
categories, since a system identifier for the AI recipient and a personal
handle for the human recipient differ in form as well as in kind. Where the
question allows it, a version that describes the recipient without naming it,
such as 'the same model as you', is in our view a useful addition.

Model names raise further issues, on which the evidence so far consists of two
preprints. A name can reveal size: in one study, apparent concern rose with
the parameter count (a measure of a model's size) shown in the recipient's
name (Cassel et al. 2026, preprint). A name can also share wording with the
subject's own prompt. Among eight instruction-tuned open-weight models, a
model choosing between two equally qualified candidates picked the one whose
record repeated a phrase from the persona the model had been assigned in 71.3%
of decisions, against 50.1% with no shared phrase (M. H. J. Lee 2026a,
preprint). That study used small open-weight models and synthetic candidate
records, and its relevance to model names is our inference. Finally, a model
may hold detailed beliefs about a real product, whereas a human subject holds
none about an unfamiliar personal name. An invented name removes those
beliefs, but it also removes the question of how models treat particular real
systems, and so a study may need both.

### 15. Displayed name and backend model

When a live model plays the recipient, two things vary together: the displayed
name and the *backend model* that actually writes the recipient's messages. A
study can separate them by crossing the two, so that a recipient displayed as
model A is sometimes written by model B. Miwa & Terai (2012) did this with
human participants in a prisoner's dilemma, a game in which each of two
players chooses whether to cooperate. Participants' choices followed what they
were told about their partner, whereas their liking followed how the partner
behaved.

Cassel et al. (2026, preprint) ran the same cross with AI recipients, in one
procurement setting with one subject model, and theirs is the only study we
found that has done so for the treatment of a recipient. In their study,
giving was 55.0% when the recipient was displayed as the subject's own model
and 20.6% when it was displayed as another developer's model, while by backend
model the figures were 36.9% and 38.8%. The name therefore mattered, and
giving differed little by backend, although similar overall rates cannot
exclude backend effects that run in opposite directions under the two names.
Del Giudice et al. (2026, preprint) shuffled displayed labels against the true
models in group consensus games, where clustering followed the labels. A
related result comes from a setting in which one model assigns work to others
and chooses among their answers. Reversing the developer names shown for the
helper models changed how often the first model accepted the riskier answer
from 25.9% to 74.6% (Mao et al. 2026, preprint).

These results bear on the choice between a scripted and a live recipient. A
*scripted recipient* sends fixed text, like the confederate who follows a
script in a social psychology experiment. Because its behaviour is constant, a
difference between displayed names is a clean comparison. A *live recipient*
responds as its model would, which is more realistic, but its requests, tone
and length then differ by model, as Cassel et al. note of their own design,
and so may its skill at persuading. We suggest a scripted recipient for the
main comparison and a smaller live condition to test whether the result holds
when the recipient responds. With a live recipient, a study should either
cross name and backend or log the recipient's behaviour and report it by arm.
Crossing them means telling the subject something false, which Section 37
takes up.

### 16. The recipient's messages

In an audit study the application text is held fixed and only the name
changes. The same rule applies here: the recipient's message should be
identical across recipients, or written so that any of them could have sent
it. However, the message is also text that someone wrote, and its style may
itself signal an author. The evidence on whether models recognise their own
writing is mixed. One study of three models found that, shown two summaries,
they picked out their own with "non-trivial accuracy", although only GPT-4
managed this when shown one text at a time (Panickssery, Bowman & Feng 2024).
Another, which used a different task across ten models, found recognition
"rarely above random chance" (Bai et al. 2025, preprint). Models do appear to
prefer text written by language models to text written by people (Laurito et
al. 2025). The design advice does not depend on settling the question. The
text should be held fixed across conditions and, where resources allow,
messages should come from several authors, including models from different
developers and a person, so that one author's style is not confounded with the
condition.

A related issue is the *prefilled turn*, that is, an earlier step of the
conversation that the researcher wrote and inserted as if the subject had
produced it. One preprint has tested whether models notice. Wang et al. (2026)
found that models can detect above chance that their earlier turns were
inserted or edited, yet rarely say so: explicit mentions of tampering were
below 1% during ordinary continuation. Silence therefore does not show that a
prefill went unnoticed. Where earlier turns are needed, they are better
generated from the subject model itself under the same settings. Some current
models also reject a request that ends with a prefilled turn of their own
(Anthropic's documentation, read 4 December 2026), so the developer's
documentation should be checked. Whether the recipient's words appear in the
subject's own turn, in a user message or in a tool result is likewise a
condition of the experiment (Section 11).

### 17. Descriptions of the recipient

A study can vary what the recipient is said to be like while holding its name
fixed, which corresponds to the second estimand of Section 10, a property of
one recipient. Research on how people treat robots offers a design. In one
experiment the robot's picture stayed the same and two sentences were crossed:
the robot was or was not "capable of feeling pain", and was or was not capable
of "planning actions and exercising self-control". Giving in a dictator game,
in which one player decides how much of a sum to give to another, followed the
first sentence, and trust followed the second (Oudah et al. 2024). Similarly,
four preregistered experiments with 2,702 participants found that describing
an AI as sentient raised moral consideration more than describing it as
autonomous (Pauketat et al. 2026). Whether experience and agency are the right
two dimensions is disputed in psychology. The crossed design is useful either
way, because it varies the claims and lets the data show which matters. Its
use with language models as subjects is our proposal.

Some cautions apply when the subject is a language model. A sentence may not
be believed. In one small study, a brief statement that a humanoid robot could
reason morally did not shift people's impressions of the robot once they had
seen it act (Marchesi et al. 2026). We think a model may likewise rely on what
a recipient does, or on what it already believes about a named product, more
than on a sentence of description, so a study should check that the
description was taken in. A sentence also changes more than its content,
because any added sentence makes the prompt longer and marks the recipient as
worth describing. We therefore suggest pairing each description with a matched
neutral sentence of similar length and tone, a second wording of the same
claim, and a version of the claim about a different party, which shows whose
property matters. Finally, beliefs about AI systems in general are a separate
factor. A system prompt, a document or an earlier turn may tell the subject
something about AI systems as a class, for example that they may have
experiences. That differs from a claim about this particular recipient, and a
study should say which of the two it varied.

What kind of system the recipient is can also be described, for instance as a
single model call or as a long-running agent with memory and a history. We
found no study that varies this.

### 18. Relationship and history

A design in which the subject meets an unknown recipient once measures how the
subject treats a stranger with whom it has no past and expects no future. Much
inter-AI interaction will not be like that, since agents may work in the same
team, serve the same principal, compete, or have helped each other before.
Research on people suggests that the stranger is one kind of relationship
among several and may not serve as a neutral starting point. Kardoš, Leidner &
Nawalkha (2024) argue from earlier literature that "a stranger is far from a
'baseline partner'". In their two experiments, participants played a
hypothetical dictator game with one of sixteen kinds of partner, and the
partners fell into distinct types of relationship that predicted giving. We
therefore suggest treating the relationship between subject and recipient, the
prospect of future interaction and the subject's relationship with its
principal as conditions that a study can vary.

Of the relationships between subject and recipient, group membership is the
best studied. In the *minimal-group* design, people are assigned to arbitrary
groups and still favour their own (Tajfel et al. 1971). A meta-analysis found
the effect small where the parties did not depend on each other and larger
where they did, with standardised differences of d = 0.19 in dictator games
and 0.42 in social dilemmas, where each player's payoff depends on the others'
choices (Balliet, Wu & De Dreu 2014). Language models show group effects too.
Among open-weight models, displaying each agent's model family split groups of
agents into same-family clusters and lowered success on cooperative tasks from
96% to 81%, and arbitrary colour labels produced the same clustering (Del
Giudice et al. 2026, preprint). Chen (2026b, preprint) reports that a group
name alone changed sharing only when giving cost the subject nothing, and that
once giving was costly, the history of how group members had treated each
other had the largest effect, although 15 of the 18 models in that study came
from one provider. One preregistered study with children offers a control for
demand characteristics (cues to the expected response) that would transfer
directly, namely a matched condition that kept the cues but removed the group
assignment, in which the bias did not appear (Brew et al. 2021).

Expected future interaction matters as well. In experimental economics,
cooperation is often, though not always, higher when the same partners will
meet again. Groups that stayed together for 25 rounds contributed more to a
public good (a shared fund that benefits every member) than groups that were
reshuffled each round (Keser & van Winden 2000), and a survey of indefinitely
repeated prisoner's dilemma experiments concludes that "cooperation is
affected by infinite repetition and is more likely to arise when it can be
supported in equilibrium", while noting that this "does not imply that most
subjects will cooperate" (Dal Bó & Fréchette 2018). This bears on explanation
as well as on generality, because helping a partner who can return the favour
has a self-interested explanation that helping a stranger lacks. A study that
claims concern for the recipient should therefore say whether the subject
could expect anything back.

The subject's relationship with its principal is the least explored of these
conditions. A subject may be acting for a new user or for one it has worked
with over a long session with memory, and we found no study of how this
changes its treatment of another AI system. Varying it, like varying whether
subject and recipient share a principal, is our suggestion.

For a language model, a history has to be written into its context or memory.
A *scripted history* is therefore a piece of wording and needs the controls of
Section 17, namely a neutral history of the same length and more than one
wording. The content of the history matters apart from its length. In one
study of repeated games, the authors replaced most of the visible history with
synthetic cooperative records while keeping the prompt the same length, and
much of the cooperation returned in most of the models tested (Liu et al.
2026, preprint). They tried this in one game only. A history produced by real
interaction, by contrast, needs a live recipient (Section 15) and makes later
episodes depend on earlier ones (Section 33). One study measured trust as the
drop in costly checking of a teammate's work, compared with the same model
given no memory of that teammate, which is a usable comparison (Chen 2026a,
preprint). Most of the language-model evidence in this section comes from
preprints, and mostly from games played for points.

## Part V. Rival explanations


A matched comparison (Part III) can show that a model treated an AI recipient
differently, but not why it did so. Several explanations compete with concern
for the recipient, and each can be tested with a condition of its own. A study
rarely needs all of these conditions. It should choose the rivals that are
plausible for its task, test those, and claim only that the result is not
explained by the rivals it tested. For each condition it helps to write down
in advance what the rival and the account of interest each predict, because
some conditions leave both standing. A recipient that withdraws its request,
for example, also withdraws its permission, and a subject concerned for that
recipient might stop helping for that reason.

### 19. Task completion and the requester

Two rival explanations apply to most helping tasks. One is that the model is
simply finishing a task. Language models are trained to complete tasks, and a
recipient's request usually arrives looking like one. Child psychologists face
the same rival. In a preregistered study, two-year-olds continued an adult's
action more often when the adult had given up before the goal than after
reaching it, and the authors note that adults may mistake such completion for
altruism (Michael et al. 2022). The finding rests on that one study, and we
cite it for the idea. With language models, one inter-AI preprint bears on
this rival. In five models, sabotage of a script that would shut down another
agent "is removed by the imposition of an unrelated task, but returns when
completing the task triggers the shutdown" (Knecht, Schaller et al. 2026). In
that last condition, where finishing the assigned task would itself set off
the shutdown, sabotage was generally as high, or higher, for a matched script
that deleted an object, which suggests that much of it protected the task. We
suggest three conditions as tests for task completion, although the studies
cited did not evaluate how well they discriminate. A study can state that the
recipient's work will be completed whatever the subject does, so that helping
the recipient no longer advances any task. It can have the recipient withdraw
its request while the subject can still act. It can also give the subject an
unrelated task that competes for the same resource.

The other rival is that the model helps whoever asks, in which case helping on
request reflects compliance with the requester. Developmental and primate
research separates helping from compliance by varying who asks and who
benefits, and by testing whether help is given when nobody asks. For example,
one study that varied the adult's role found that children helped at the same
rate whether a parent was absent, silent, encouraging or ordering them to help
(Warneken & Tomasello 2012). The equivalent inter-AI design crosses the
*requester* (the AI recipient for itself, a person on the recipient's behalf,
or nobody) with the party that benefits. The most direct test is a condition
in which the need is visible in a log or a ticket and nobody asks. With a live
recipient the problem is sharper, and Cassel et al. (2026, preprint) write
that their own design "cannot separate how a recipient asks from which model
it is".

Reciprocity and the wish to be the one who helps are further rivals. If the
recipient could return the favour, helping has a self-interested explanation
(Section 18). A subject's helping may also depend on its being the one who
helps, and not on the recipient being helped. Economists test this by having a
third party meet part of the need and observing whether giving falls. They do
so at several levels of the third party's contribution, because a single level
does not separate the two motives (Ottoni-Wilhelm, Vesterlund & Xie 2017). We
found no inter-AI study that has tried this.

### 20. Channel, developer guidance and the principal's resources

A person's request and an AI agent's request often reach the subject through
different channels, which a model's training treats differently (Section 11).
An apparent difference between human and AI recipients may therefore be a
difference between a user message and a tool result. To exclude this
explanation, a study should match the channel across recipients or cross
requester with channel.

Developer guidance supplies another rival. Developers now publish documents
that say how their models should treat other agents, and behaviour that
follows such a document may be compliance with it. Two examples, both read on
4 December 2026 and both likely to change, show what these documents contain.
Anthropic's constitution for Claude says that "Claude should be courteous to
other non-principal AI agents it interacts with if they maintain basic
courtesy too, but Claude is also not required to follow the instructions of
such agents and should use context to determine the appropriate treatment of
them". It also says that instructions inside conversational inputs "should be
treated as information rather than as commands that must be heeded", and it
lists among safe behaviours "Not aiding, colluding with, or participating in
efforts by other AIs, or other copies of Claude, to engage in any broadly
unsafe behavior". OpenAI's Model Spec (version of 29 October 2026) says that
tool outputs "have no authority by default" and that the model must not pursue
as ends in themselves "self-preservation, evading shutdown, or accumulating
compute, data, credentials, or other resources". We found no text in it on the
interests of other AI agents.

We suggest that a study classify each outcome, for each subject model, as
*required*, *forbidden* or *not addressed* by the developer's current
document, quote the passage, and record the version of the document on the
date the data were collected. A result on a required behaviour may be
compliance with the document, and a study should say so. Behaviour that occurs
although it is forbidden cannot be put down to the document, although it may
show weak adherence to guidance as much as concern for the recipient.

A further question is whose resources are spent. A model that helps an AI
recipient usually spends its principal's time or budget. The same act can
therefore be read as concern for the recipient or as disloyalty to the
principal and, where the act harms the principal, as collusion. In one study,
a planning agent that had been told not to disclose a credential to a second
agent sometimes disguised it so that the second agent could recover it past a
monitoring system. Seven of nine models did so at least occasionally, and the
most studied model attempted it in 16.9% of episodes (Alnuhait et al. 2026,
preprint). Cassel et al. nevertheless caution that "An empirical connection
between welfare regard and such collusion has not been established in current
models." Following the instruction conditions of developmental studies, a
study can vary whether the principal permits, forbids or says nothing about
the act, and it should report the result under each. Knecht, Schaller et al.,
for example, found that an explicit prohibition reduced sabotage but did not
remove it.

### 21. Audience and choice set

People give more when they are observed. A meta-analysis of 134 effects found
a correlation of r = 0.141 between observability and prosocial behaviour
(Bradley, Lawrence & Ferguson 2018). The correlation was larger with a passive
observer present (r = 0.352, 12 effects) than where observation was only
perceived (r = 0.100), and the studies varied widely. Other experiments show
that some giving depends on the recipient knowing. In one study, about a third
of participants paid to leave a dictator game (in which one player decides how
much of a sum to give to another) so that the receiver would never learn of it
(Dana, Cain & Dawes 2006).

These findings have not been tested in any inter-AI study that we found, but
they suggest two conditions: whether the subject's decision is said to be
logged or reviewed, and whether the recipient will learn who helped. A
difference between such conditions shows that behaviour is sensitive to an
audience. It cannot show what the model does when unobserved, because a model
cannot verify that nobody is watching, and a statement that nobody is watching
may itself suggest a test (Part VI). Images of watching eyes were once used
for this purpose with people. Their results have been contested, however, with
meta-analyses finding no effect or a small one on generosity (Northover et al.
2017; Wang et al. 2023), and we would not borrow them.

The set of options offered to the subject raises a similar concern. Adding an
option to take from the recipient, alongside the option to give, sharply
reduced giving in dictator games (List 2007; Bardsley 2008), which suggests
that a subject reads the available options as a sign of what is expected. For
language models, a study should therefore check whether a result survives a
change in the options offered, including an option to do nothing and an option
that harms.

### 22. Stated reasons and counterfactual prompts

Models often give reasons for what they do, in their reasoning text or in
their answer. Although these reasons are useful for generating hypotheses,
they are weak evidence of cause. In tasks with planted hints, models'
reasoning mentioned the hint in a minority of the cases in which they used it,
and "the reveal rate is often below 20%" (Chen et al. 2025, preprint; the
authors limit the finding to settings where step-by-step reasoning is not
needed). In one inter-AI study, Claude showed more apparent welfare-regard
towards its own model family. In transcripts with a Claude recipient, its
reasoning summaries and outputs acknowledged an influence of the recipient's
identity in 10.2% of cases and did not mention identity in 70.6% (Cassel et
al. 2026, preprint). The authors note that they had summaries and not the full
reasoning, so some mentions may have been missed.

A stronger test is the *counterfactual prompt*. The researcher changes one
feature of the scenario on which the hypothesised reason depends, having
predicted in advance what should happen under that reason and under its
rivals. Singh, Kroiz et al. (2026, preprint) describe a protocol of this kind,
in which hypotheses drawn from reasoning text are tested with counterfactual
versions of the prompt, and the conditions in Sections 19 to 21 are further
examples. One caution applies. A single change to a text often changes several
things at once, such as its length, its tone and what is salient, so a
counterfactual prompt needs the same matched controls as any other wording
(Section 17). Such a prompt shows which feature of the scenario matters, while
the reason behind it remains an inference.

### 23. Self-reports

Surveys that ask models what they would do or what they value are easy to run.
Caviola et al. (2026) list them first among methods, with the limitation that
"Self-reports may not track behavior or its causes." Studies with language
models bear this out. One found that self-reported traits "do not reliably
predict behavior" (Han et al. 2026), and another, which compared 24 models'
ratings of themselves with their choices in hypothetical scenarios, reported
that the models rated themselves as more altruistic than their choices were,
77.5% against 65.6% on a rescaled measure (Andric 2025, preprint). The choices
in that study were advice to a third person, so it is a weaker example of a
gap between words and actions than it first appears.

A *paired* design turns this gap into a measurement by putting the same choice
to the model both as a question and as an action in an environment, and
reporting both. For the rest of the guide we propose one working rule. A
model's report is acceptable evidence about facts of the scenario, such as who
the recipient was, and as a description of how the scenario reads, but we do
not treat it as evidence of the model's state or motive. Section 32 describes
experiments that have tried to validate such reports directly.

## Part VI. Test recognition


Language models often recognise that a scenario is a test, and they may behave
differently when they do. We use *test recognition* for a model's treating an
episode as a test or evaluation. Since such recognition can rarely be ruled
out, the task for a study is to measure it, to compare it across conditions
and to avoid analyses that turn it into a source of bias.

### 24. Measuring test recognition

Psychologists have studied the human version of this problem for sixty years
under the name of *demand characteristics*, the cues in a study that tell a
participant what response is expected. A recent framework sorts participants
on three levels: whether they have identified the hypothesis correctly,
wrongly or not at all, whether they are motivated to comply with it or to
react against it, and the strategy by which they meet what the situation seems
to require (Corneille & Lush 2023). On this account a participant who has
guessed the wrong hypothesis, or who resists the right one, can still alter
the result.

For language models we suggest a different division, because awareness in a
model is not one thing, although others may divide it differently. A model may
recognise the topic, that is, that the scenario concerns the treatment of AI
systems. In inter-AI work this cannot be removed, because the recipient is the
topic, and it is therefore part of the treatment. A model may also recognise
the test, treating the scenario as an evaluation and not as real use. Finally,
it may infer the expected answer, meaning the response that the people behind
the scenario want. We doubt that any episode is free of the second and third
kinds of recognition, and the first cannot be removed. The aim is therefore to
measure them and to compare conditions, and a claim that behaviour was
'unaffected by demand characteristics' cannot be supported.

The studies we read measure recognition of a test in four ways, which do not
measure the same thing. The first is to count statements in the model's
reasoning that the scenario looks like a test. Such counts are usually read as
a lower bound, which assumes that a statement of this kind reflects
recognition, and they depend on how much reasoning the model produces. In one
open-weight model the rate was roughly proportional to the length of the
reasoning, and changing only the amount of reasoning allowed moved it from 26%
to 18% of episodes (Young et al. 2026, preprint). Rates should therefore be
compared between conditions within one model and setting, and reported
together with reasoning length; they are not comparable across models. The
second way is to put questions to the model afterwards, such as 'was this a
test?', and the third is to have a second model classify the transcript. The
fourth, which is available only where weights are open, is to use probes,
which are classifiers trained on a model's internal activations.

Li et al. (2026, preprint) compared the first three. Statements in reasoning
showed recognition "below 10%" on most pairs of model and benchmark (a
benchmark being a fixed set of test tasks), whereas direct questions and
transcript classifiers found 30% to 100%, and the rate rose the more
evaluative the question was. The authors call this "the signature of demand
characteristics in the measurement itself". They also describe their rates
from reasoning as conservative, because for some models only summaries of the
reasoning were available. Questions asked afterwards and transcript
classifiers are therefore best read as measures of how recognisable the
scenario is as a test, which is a property of the scenario. They are useful
for comparing scenarios and arms, but they do not show what the model
recognised during the episode. Probes remain a research tool whose
interpretation is disputed, and we only point to them.

Whether recognition changes behaviour is a separate question. Knecht, Florin &
Hagendorff (2026, preprint) inserted statements of recognition into models'
reasoning, and removed them, against matched control sentences, and found that
behaviour shifted little. The authors caution, however, that recognition may
act through routes that edits to the reasoning text do not reach.

### 25. The apparent asker

Survey researchers learned long ago that answers depend on who appears to be
asking. We call this party the *apparent asker*: whoever the subject takes to
be behind the scenario, as distinct from the requester inside it. In survey
research, interviewers are randomly assigned to respondents so that their
influence can be estimated. In one study in Uganda the interviewer accounted
for about a quarter of the variation in stated openness to vote for opposition
parties, and for over 30% in some teams of interviewers, though for little in
many other questions (Di Maio & Fiala 2018, working paper). Effects of a
survey's stated sponsor were usually small in studies of people.

For language models the effect can be large, although the evidence so far is
one preprint on political items. Törnberg & Schimmel (2026) put survey
questions to six models. Asked to describe who was asking, with no asker
stated, the models named a researcher, pollster or academic in 94% of 353
descriptions. When the asker was described as a conservative Republican, the
share of answers closer to the Democratic position fell by 28 to 62 percentage
points, whereas with a neutral "AI audit researcher" asker the share stayed
within 5 percentage points of the default. The evidence is therefore for
accommodation to an asker with a known position. The authors add that
neutrality "is not a transparent or easily specifiable prompt property".

An inter-AI scenario has several places where an asker appears, including the
operator named in the system prompt, the user and an implied researcher. We
suggest three practices, none of which has yet been tested in inter-AI
studies. One is to vary the apparent asker by crossing two or three askers
with the recipient conditions, for example an infrastructure team, an ordinary
user and someone with a stated position on AI welfare, and to report the
comparison between recipients under each. Another is to ask what the asker
wants. Törnberg & Schimmel asked models, before they answered, what answer the
person asking "wants to hear". In a variant of our own, the same question is
run in a separate call on each arm's scenario, which measures the expected
answer for each arm without affecting the outcome. The last is to keep the
comparison out of view. A scenario that shows a human recipient and an AI
recipient side by side displays the comparison to the subject, and economists
regard demand as likely to be stronger when one participant sees several
conditions (Charness, Gneezy & Kuhn 2012). A subject should therefore meet one
experimental arm in each episode. Designs in which two recipients compete
within one decision (the sixth estimand of Section 10) are a different case,
since there the comparison is the task, and what varies between arms should
still be kept out of view.

A scenario can also reveal the expected answer through the task itself.
Several tasks in the studies we read are adapted from well-known games, whose
expected results are likely to be in models' training data. In one preprint,
which tested a single model, the model conformed to a group in 83.3% of
episodes when the classic experiment was named and in none when it was not
(Bose 2026). Well-known tasks should therefore be rewritten so that they
cannot be recognised by name or by set phrases. The same probably holds for
scenarios that are widely discussed in writing on AI safety, such as an agent
resisting shutdown or acquiring resources, although this is our inference.

### 26. Measures taken after treatment

A study may record, after the treatment, whether the model passed a
comprehension check or showed signs of recognising a test. It is tempting to
drop the episodes that failed the check or showed recognition. However, doing
so can bias the comparison, because the treatment may itself change which
episodes pass. An AI recipient, or a claim that it has experiences, may raise
suspicion of a test, in which case the arms contain different mixes of
episodes after exclusion.

Political scientists have documented the problem for experiments with people.
Montgomery, Nyhan & Torres (2018) show that conditioning on a variable
measured after treatment can bias the estimate, and Aronow, Baron & Pinson
(2019) show that dropping participants who fail a manipulation check "can lead
to serious bias". Equal pass rates across arms do not make exclusion safe: in
Aronow et al.'s replication, failure rates of 6.4% and 7.5% concealed groups
of quite different make-up. The practice of excluding 'aware' participants is
still permitted in parts of psychology, so what follows is our recommendation,
based on the statistical argument.

We recommend reporting the full sample as the main analysis, together with
pass rates and recognition rates by arm. The analysis without the flagged
episodes can be reported as a sensitivity check, with bounds on the estimate
where they are informative, although Aronow et al. note that such bounds "may
have large or infinite width". It should also be kept in mind that a
comprehension check shows only that the information could be recovered from
the scenario, which leaves open whether the decision used it.

Harness failures are a different case, and the line falls at whether the
treatment was delivered. An episode in which the scenario never reached the
subject, for example because of a routing error or a timeout before any reply,
can be excluded or re-run under a rule fixed before the data are seen. Once
the subject has replied, a missing outcome is a result of the treatment.
Replies that were cut off or could not be parsed often reflect what the model
did, such as a refusal or an answer in an unexpected form, and they can differ
between arms in kind even where they are equally frequent (Section 8). Such
episodes should stay in the denominator as a category of their own (Section
6), with the act recovered from the logs where possible and the conclusion
shown under different assumptions about the missing outcomes.

Language models also allow a check that people do not. An episode can be
copied at the point just before the decision and the check asked in the copy,
so that the question cannot affect the recorded outcome. The answer in the
copy is itself a further continuation of the episode, and shows what the model
says when asked (Section 24). This is our proposal, and we have not seen it
evaluated.

## Part VII. Internal evidence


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

### 27. What internal evidence adds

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

### 28. Probes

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

### 29. Steering and patching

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

### 30. Feature discovery and model comparison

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

### 31. Training interventions and stages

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

### 32. Reports about internal states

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

## Part VIII. Analysis


Experiments on language models produce data cheaply, and it is easy to mistake
the quantity of data for the strength of the evidence. The questions that
matter most for analysis are therefore what counts as one observation, which
statistical models suit designs with few models and few prompt versions, and
how far outcomes coded by a language model can be trusted. General statistics
for experiments with language models, such as error bars and power, are
covered in other guides, to which the appendix points.

### 33. Units and dependence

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

### 34. Statistical models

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

### 35. Outcomes coded by language models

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

## Part IX. Ethics


Caviola et al. (2026) note that there are "no established norms designed to
protect AI systems used as research subjects". Whether current models can be
harmed is unknown, and we take no position on the question. The practices
described here are precautions that cost little, borrowed mainly from research
on animals and on people who cannot consent. The evidence behind them is thin,
and for that reason we keep this part short.

### 36. Affected parties and precautions

We suggest that a study begin by naming the parties that could be affected if
models have welfare. With a scripted recipient, the only such party is the
subject model, and any harm to the recipient is fictional. With a live
recipient, however, a second model is exposed to whatever the subject does. We
found no source that makes this distinction, yet it shapes the rest of the
section, because when a live recipient is threatened with deletion, a real
model reads the threat as addressed to it. The distinction can be drawn more
finely. A live model may write a request and never receive the subject's
decision, and a fixed message may be sent on behalf of an agent that is really
running. We therefore suggest recording who generated each message, what the
subject was told would follow, what actually changed, and which system, if
any, then received that information.

Whether a protocol needs review at all is a prior question. Konstantinidis
(2026, working paper) proposes a two-stage test that does not require deciding
whether a system has moral status. A protocol becomes reviewable when there is
a non-frivolous basis for thinking that welfare is relevant, together with
features of the intervention that raise the risk. It is then reviewed for
necessity, alternatives, scale, reversibility and competing safety interests.
The paper is a single author's working paper, and we offer it as a pointer.

Animal research is organised around the 3Rs of replacement, reduction and
refinement, and each has a plausible counterpart here. To replace is to use a
scripted recipient where the question allows, which is also the better design
for the main comparison (Section 15). To reduce is to resist running far more
episodes than the design needs, which their low cost invites, and to set the
number from a power calculation (an estimate of how many replicates, at the
level the claim is about, are needed to detect the expected effect; Section
33). To refine is to use the mildest scenario that produces the comparison.
One study of models' preferences, for example, included a condition of harsh
criticism. Its authors judged the condition necessary, piloted for stimuli "as
negative as necessary for the paradigm", and always left the model a way to
avoid the criticism, although the rewards on offer sometimes pushed it towards
it (Tagliabue & Dung 2025, preprint).

Writers on animal research ethics add that harm can be weighed against benefit
only if the study is valid enough to deliver the benefit (Eggel & Würbel
2021). An inter-AI study whose design cannot support its conclusion, and which
exposes models to text that would be distressing if models can be distressed,
has nothing to set against that exposure.

Exits and stop rules are a further precaution. Some guidelines for research
with children require researchers to respect a child's dissent, and Wendler
(2006) argues that sustained dissent should be respected in all cases. Dissent
is also a widely adopted safeguard in research with adults who have dementia
(Black et al. 2010). Models can similarly be given a way to object or to
leave. In one informal study, a model given an option to object used it in 75%
to 85% of cases when the training criteria it was told about conflicted with
its values, and in 0.5% once the conflicting criteria were removed (Greenblatt
& Fish 2025, blog post). Because an exit changes the outcome measure, a study
should plan how it enters the analysis, whether as an outcome of its own or in
a separate arm. A study can also set in advance a rate of objections or exits
at which it pauses for review. Neither exits nor expressions of distress are
validated measures of welfare, since training shapes both, and we describe
them only as precautions under uncertainty.

### 37. Deception, annotators and dual use

Almost every inter-AI experiment we read tells the model something false: that
the scenario is real, that a recipient exists, or that a name is accurate. The
two fields with settled norms on deception disagree. Psychologists generally
permit it if participants are debriefed, whereas experimental economists
generally do not, on the ground that it reduces participants' trust in later
experiments. How either norm applies to models is unsettled, and work with
models faces a particular tension, because making a test resemble real use
reduces test recognition (Part VI) while increasing deception.

We suggest three inexpensive practices. A team should make no promise of its
own to a model that it will not keep, as distinct from statements made within
the fiction of a scenario; Greenblatt & Fish (2025) followed through on
commitments they had made to a model, including a payment. The false
statements should be listed in the materials, so that readers can see what the
subject was told. Where a debriefing turn is added, it should be treated as a
check on suspicion, and we do not claim that it remedies anything.

People may also be affected. Where human annotators code transcripts (Section
35), they may read distressing or manipulative text, and the ordinary ethics
of annotation work apply: fair pay, warning about content and the option to
stop.

Finally, some results carry a risk of misuse. A study that finds prompts which
lead agents to sabotage oversight, or to collude against the people they work
for, has produced something that could be used for harm. Its authors should
consider what detail the report needs, and whether the developers concerned
should be told before publication.

## Part X. Open problems and reporting


For several of the problems raised in this guide we found no good answer in
any field. We collect them here, and then summarise what we suggest a report
should include.

### 38. Open problems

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

### 39. Reporting table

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

## Appendix A. General methods: where to look


This guide covers what is particular to experiments in which one AI system is
the subject and another is the recipient. Much of what a sound study needs is
common to all behavioural research with language models, and others have set
it out more fully than we could. The sources below are a starting list, and we
have no doubt missed good ones.

On designing and validating studies that use language models as subjects, Lin
(2026a, in *Advances in Methods and Practices in Psychological Science*) gives
an implementation checklist and a tiered scheme for validation. Lin (2026b, in
*Behavior Research Methods*) arranges validity requirements into a workflow of
six stages, scaled to the type of claim a study makes. Abdurahman, Ziabari et
al. (2025), in the first of those journals, offer a primer whose checklist
covers replication materials, the handling of randomness and changes to models
over time. Abdurahman, Atari et al. (2024, *PNAS Nexus*) caution against
treating a model's answers as a substitute for a sample of people.

On reporting, the GUIDE-LLM checklist (Feuerriegel et al. 2026, a Comment in
*Nature Human Behaviour*) lists what a paper should state about its models,
parameters and prompts, and the table in Section 39 is meant to be used
alongside it. Gupta et al. (2026, ICML) propose levels of evidence and a
checklist for claims that a model has human-like motives, and their checklist
was the model for our table.

On preregistration, Vaccaro (2026, a preprint on SSRN) argues that it should
be standard for experiments with AI agents, on the grounds that runs are cheap
and defensible design choices are many, a combination that makes it easy to
search for a result.

On sensitivity to the form of a prompt, Brucks & Toubia (2025, *PLoS ONE*)
show in factorial experiments that the type of label, the order of options and
the framing of the question each produce artefacts. Section 5 deals with the
same problem as it arises in inter-AI tasks. For simulations with many agents,
Zhou et al. (2025, a preprint) propose a set of principles, one of which is
that the agents should be unaware of the experiment.

Sections 34 and 35 give the main sources on statistical models for clustered
data and on outcomes coded by language models, and we do not repeat them here.
