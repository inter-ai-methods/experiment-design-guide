# Part IX. Ethics


Caviola et al. (2026) note that there are "no established norms designed to
protect AI systems used as research subjects". Whether current models can be
harmed is unknown, and we take no position on the question. The practices
described here are precautions that cost little, borrowed mainly from research
on animals and on people who cannot consent. The evidence behind them is thin,
and for that reason we keep this part short.

## 36. Affected parties and precautions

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

## 37. Deception, annotators and dual use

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
