---
title: "Ten Questions to Ask Before Shipping an Agent to Production"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# Ten Questions to Ask Before Shipping an Agent to Production

1. **What can this agent do without asking a human?** A credible answer is an enumerated permission list, each entry justified — not "we trust the model."
2. **What happens when it is wrong?** A credible answer names the blast radius and shows the human-in-the-loop gate on every irreversible action.
3. **What does the model see that the UI does not show?** A credible answer includes an audit of tool descriptions and metadata — the tool-poisoning surface. **[V]**
4. **How would we know an injection attempt happened yesterday?** A credible answer points to specific trace fields and a review cadence, not "we'd notice."
5. **What gates a change to this system?** A credible answer: an eval suite that every change must pass, with the rubric written down.
6. **How was the judge calibrated?** A credible answer shows LLM-as-judge scores checked against human labels, with a drift-recheck schedule.
7. **What does one run cost, and what does a bad month cost?** A credible answer has measured token telemetry and a budget alarm — not an estimate from launch week.
8. **Is this in scope for binding regulation?** A credible answer maps the system against EU AI Act risk categories and names who made the call. **[V]**
9. **Where does this sit on NIST's four functions?** A credible answer is a one-whiteboard mapping to Govern / Map / Measure / Manage. **[V]**
10. **What is the kill criterion?** A credible answer names the metric and threshold at which this agent gets turned off — decided now, while nobody is defensive.

---

**Next:** [Ten Resources](resources.md)
