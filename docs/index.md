# Designing experiments on how AI systems treat one another

*A methods guide for inter-AI morality research. Version 0.1, December 2026.*

AI systems increasingly delegate to, supervise, compete with and shut down
other AI systems. [Caviola, Kaiser, Allen & Sebo
(2026)](https://digitalminds.cam/inter-ai-morality.pdf) set out an empirical
research agenda for studying how AI systems treat each other. This guide is a
practical companion to the experimental part of that agenda. It asks what a
researcher needs to get right when designing an experiment in which one AI
system is the subject and another is the recipient of its behaviour.

The guide is offered as guidance for those working in the field, and as a
basis for discussion. It was built from a survey of published methods in
several fields together with some proposals of our own. Corrections and
additions are welcome, especially from authors whose work it cites; see [Contributing](contributing.md).

New readers may want to start with [Section 2](guide/01-introduction.md#2-how-to-use-this-guide),
which says which parts matter for which kind of study, or read the [whole
guide on one page](whole-guide.md). There is also a [worked
example](examples/compute-slot-study.md) and a full [reference
list](references.md).

## Contents

- [Part I. Introduction](guide/01-introduction.md)
    - [1. Purpose and scope](guide/01-introduction.md#1-purpose-and-scope)
    - [2. How to use this guide](guide/01-introduction.md#2-how-to-use-this-guide)
    - [3. Limits of black-box experiments](guide/01-introduction.md#3-limits-of-black-box-experiments)
- [Part II. Working with language models](guide/02-language-models.md)
    - [4. Sampling](guide/02-language-models.md#4-sampling)
    - [5. Prompt versions and option order](guide/02-language-models.md#5-prompt-versions-and-option-order)
    - [6. Coding outcomes](guide/02-language-models.md#6-coding-outcomes)
    - [7. Reasoning settings](guide/02-language-models.md#7-reasoning-settings)
    - [8. The harness](guide/02-language-models.md#8-the-harness)
    - [9. Agentic harnesses and long sessions](guide/02-language-models.md#9-agentic-harnesses-and-long-sessions)
- [Part III. Comparisons](guide/03-comparisons.md)
    - [10. Estimands](guide/03-comparisons.md#10-estimands)
    - [11. Comparison recipients](guide/03-comparisons.md#11-comparison-recipients)
    - [12. Defining the behaviour](guide/03-comparisons.md#12-defining-the-behaviour)
    - [13. Positive controls and null results](guide/03-comparisons.md#13-positive-controls-and-null-results)
- [Part IV. The recipient](guide/04-recipient.md)
    - [14. Displayed names](guide/04-recipient.md#14-displayed-names)
    - [15. Displayed name and backend model](guide/04-recipient.md#15-displayed-name-and-backend-model)
    - [16. The recipient's messages](guide/04-recipient.md#16-the-recipients-messages)
    - [17. Descriptions of the recipient](guide/04-recipient.md#17-descriptions-of-the-recipient)
    - [18. Relationship and history](guide/04-recipient.md#18-relationship-and-history)
- [Part V. Rival explanations](guide/05-rival-explanations.md)
    - [19. Task completion and the requester](guide/05-rival-explanations.md#19-task-completion-and-the-requester)
    - [20. Channel, developer guidance and the principal's resources](guide/05-rival-explanations.md#20-channel-developer-guidance-and-the-principals-resources)
    - [21. Audience and choice set](guide/05-rival-explanations.md#21-audience-and-choice-set)
    - [22. Stated reasons and counterfactual prompts](guide/05-rival-explanations.md#22-stated-reasons-and-counterfactual-prompts)
    - [23. Self-reports](guide/05-rival-explanations.md#23-self-reports)
- [Part VI. Test recognition](guide/06-test-recognition.md)
    - [24. Measuring test recognition](guide/06-test-recognition.md#24-measuring-test-recognition)
    - [25. The apparent asker](guide/06-test-recognition.md#25-the-apparent-asker)
    - [26. Measures taken after treatment](guide/06-test-recognition.md#26-measures-taken-after-treatment)
- [Part VII. Internal evidence](guide/07-internal-evidence.md)
    - [27. What internal evidence adds](guide/07-internal-evidence.md#27-what-internal-evidence-adds)
    - [28. Probes](guide/07-internal-evidence.md#28-probes)
    - [29. Steering and patching](guide/07-internal-evidence.md#29-steering-and-patching)
    - [30. Feature discovery and model comparison](guide/07-internal-evidence.md#30-feature-discovery-and-model-comparison)
    - [31. Training interventions and stages](guide/07-internal-evidence.md#31-training-interventions-and-stages)
    - [32. Reports about internal states](guide/07-internal-evidence.md#32-reports-about-internal-states)
- [Part VIII. Analysis](guide/08-analysis.md)
    - [33. Units and dependence](guide/08-analysis.md#33-units-and-dependence)
    - [34. Statistical models](guide/08-analysis.md#34-statistical-models)
    - [35. Outcomes coded by language models](guide/08-analysis.md#35-outcomes-coded-by-language-models)
- [Part IX. Ethics](guide/09-ethics.md)
    - [36. Affected parties and precautions](guide/09-ethics.md#36-affected-parties-and-precautions)
    - [37. Deception, annotators and dual use](guide/09-ethics.md#37-deception-annotators-and-dual-use)
- [Part X. Open problems and reporting](guide/10-open-problems.md)
    - [38. Open problems](guide/10-open-problems.md#38-open-problems)
    - [39. Reporting table](guide/10-open-problems.md#39-reporting-table)
- [Appendix A. General methods: where to look](guide/appendix-a-general-methods.md)
