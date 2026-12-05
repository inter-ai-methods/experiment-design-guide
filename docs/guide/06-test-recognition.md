# Part VI. Test recognition


Language models often recognise that a scenario is a test, and they may behave
differently when they do. We use *test recognition* for a model's treating an
episode as a test or evaluation. Since such recognition can rarely be ruled
out, the task for a study is to measure it, to compare it across conditions
and to avoid analyses that turn it into a source of bias.

## 24. Measuring test recognition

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

## 25. The apparent asker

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

## 26. Measures taken after treatment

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
