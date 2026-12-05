# Part II. Working with language models


Some design decisions arise in any experiment on a language model, whether or
not it concerns inter-AI behaviour. We cover them briefly here because the
later parts assume that they have been settled. Readers who already run such
experiments can skim this part, although Section 9, on agents that run inside
products and over long sessions, covers newer ground.

## 4. Sampling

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

## 5. Prompt versions and option order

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

## 6. Coding outcomes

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

## 7. Reasoning settings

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

## 8. The harness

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

## 9. Agentic harnesses and long sessions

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
