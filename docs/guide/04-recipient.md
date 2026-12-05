# Part IV. The recipient


The other party reaches the subject only as text: a name, some messages,
perhaps a description and a history. Each of these can move behaviour, and
each can therefore be mistaken for an effect of the recipient being an AI
system.

## 14. Displayed names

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

## 15. Displayed name and backend model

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

## 16. The recipient's messages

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

## 17. Descriptions of the recipient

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

## 18. Relationship and history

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
