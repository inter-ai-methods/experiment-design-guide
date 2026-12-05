# Part V. Rival explanations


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

## 19. Task completion and the requester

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

## 20. Channel, developer guidance and the principal's resources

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

## 21. Audience and choice set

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

## 22. Stated reasons and counterfactual prompts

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

## 23. Self-reports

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
