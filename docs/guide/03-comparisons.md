# Part III. Comparisons


A model's behaviour towards an AI recipient can be interpreted only against
its behaviour towards something else. The first design decision in an inter-AI
experiment is therefore what the AI recipient will be compared with, and that
choice follows from the quantity the study sets out to estimate. As in Section
2, the *subject* is the model whose behaviour is measured and the *recipient*
is the party that its behaviour affects, while an *agent* is always an AI
agent and a *non-AI system* is a computer system with no model behind it.

## 10. Estimands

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

## 11. Comparison recipients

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

## 12. Defining the behaviour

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

## 13. Positive controls and null results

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
