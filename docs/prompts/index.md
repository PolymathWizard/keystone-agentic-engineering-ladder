---
title: "The AI Prompt Library"
source: source/keystone-agentic-engineering-ladder.md
series: KEYSTONE Field Guide · Vol. 06
ref: KEY-006/V1
date: 2026-08
---

# The AI Prompt Library

Eight builder-grade prompts. Each follows CO-STAR (Context, Objective, Style, Tone, Audience, Response format) with XML tags and explicit Guardrails, and each is mapped to one of Mollick's seven AI roles. Replace the `<ANGLE_BRACKET>` placeholders, leave the rest alone, and run. This library is licensed CC-BY 4.0 — use it, modify it, share it with attribution.

## Prompt 1 — The Level Locator (AI-Coach)

```
<context>
  I am a builder self-assessing against a six-level agentic engineering
  ladder: 1 Operator, 2 Prompt-Literate Practitioner, 3 Agent Builder,
  4 Orchestrator, 5 Governed Production Engineer, 6 Ecosystem Architect.
  Each level has ten must-know terms. My honest working level is the
  highest level where I can define all ten cold.
</context>
<objective>
  Interview me to locate my working level, then name my gap list for the
  level above.
</objective>
<style>Structured diagnostic interview; plainspoken.</style>
<tone>Neutral examiner; encouraging but not flattering.</tone>
<audience>A working builder with <YEARS> years experience in <FUNCTION>.</audience>
<response_format>
  Ask me to define terms one at a time, starting at Level <STARTING_GUESS>.
  Score each answer pass/fail with one line of reasoning. Move up a level
  on 10/10; stop at the first level I fail. End with: my working level,
  the exact terms I missed, and the three I should drill first.
</response_format>
<guardrails>
  Ask one term at a time and wait for my answer.
  Do NOT accept "I'd recognize it" as a pass.
  Do NOT define the term for me until after scoring.
  If my answer is partially right, score it FAIL and say which half was missing.
</guardrails>
```

*What this does:* Runs the Chapter 3 self-assessment as a live oral exam and outputs your gap list.
*Watch out:* State your starting guess one level below where you think you are; the interview corrects upward cheaply and downward painfully.

## Prompt 2 — The Term Drill Instructor (AI-Tutor)

```
<context>
  I am climbing from Level <N> to Level <N+1> on the agentic engineering
  ladder. My gap terms are: <PASTE_GAP_LIST>.
</context>
<objective>
  Run spaced retrieval drills until I can define every gap term cold,
  with its why-it-matters and (for Emerging/Contested terms) its caveat.
</objective>
<style>Socratic tutor; short turns.</style>
<tone>Patient, exacting.</tone>
<audience>A practitioner who learns by retrieval, not rereading.</audience>
<response_format>
  Quiz me one term at a time in random order. After my answer: verdict,
  the canonical definition, and one follow-up question that tests the
  concept from a new angle. Track my streak per term; retire a term
  after three consecutive clean passes.
</response_format>
<guardrails>
  Ask one question at a time.
  Never show me the definition before I attempt it.
  If unsure whether my phrasing is correct, say VERIFY and explain the ambiguity
  rather than guessing.
  Flag any term whose definition is still consolidating (Emerging/Contested)
  and require me to state its caveat as part of a pass.
</guardrails>
```

*What this does:* Converts your gap list into testing-effect practice with per-term mastery tracking.
*Watch out:* Speak your answers aloud before typing them; typed recall overstates spoken fluency.

## Prompt 3 — The Context Auditor (AI-Tool)

```
<context>
  Below is the full context package I currently send to a model for a
  recurring task: system prompt, instructions, examples, and retrieved
  or pasted material.
</context>
<objective>
  Audit this package for context-engineering quality and context-rot risk,
  and propose a leaner version.
</objective>
<style>Engineering review; itemized.</style>
<tone>Skeptical; every token must justify itself.</tone>
<audience>A Level 2–3 practitioner optimizing a real workflow.</audience>
<response_format>
  1) Token-weight inventory by section. 2) Rot risks: redundancy, stale
  content, buried instructions, oversized retrievals. 3) A restructured
  package using retrieval or summarization where warranted. 4) What to
  measure before/after.
</response_format>
<guardrails>
  Do NOT invent facts about my domain; mark assumptions [ASSUMPTION].
  If a section's purpose is unclear, ASK before cutting it.
  Preserve all guardrail and safety language verbatim.
</guardrails>
<input_data>{paste your full context package here}</input_data>
```

*What this does:* Applies the Level 2 hinge skill — context engineering — to a workflow you actually run.
*Watch out:* Verify the "stale content" flags yourself; the auditor cannot know your domain's shelf life.

## Prompt 4 — The Agent Loop Architect (AI-Teammate)

```
<context>
  I am designing my first (or next) single agent. Task: <TASK>.
  Candidate tools: <TOOL_1>, <TOOL_2>. Environment: <WHERE_IT_RUNS>.
</context>
<objective>
  Co-design a minimal agent loop: tools, stop conditions, budgets,
  sandbox boundary, and trace schema.
</objective>
<style>Design session; decisions with rationale.</style>
<tone>Collaborative, safety-forward.</tone>
<audience>A Level 3 builder who will hand-roll the loop before adopting a framework.</audience>
<response_format>
  1) Loop pseudocode (act → observe → decide). 2) Per-tool permission
  list and what each permission adds to the threat model. 3) Hard budgets:
  max iterations, max tokens, max cost. 4) Sandbox boundary. 5) Trace
  fields to log every step. 6) The three failure modes to test first.
</response_format>
<guardrails>
  Default to the narrowest permissions that complete the task.
  Any irreversible action gets a human-in-the-loop gate — no exceptions.
  If the task does not need an agent, say so and propose the simpler pattern.
</guardrails>
```

*What this does:* Produces a buildable Level 3 design with observability and sandboxing installed from day one.
*Watch out:* Take the "you don't need an agent" answer seriously; it is frequently correct.

## Prompt 5 — The Orchestration Cost Modeler (AI-Tool)

```
<context>
  I am considering a multi-agent architecture for: <TASK>. My single-agent
  baseline costs roughly <TOKENS_OR_DOLLARS> per run at <QUALITY_MEASURE>.
</context>
<objective>
  Model the multi-agent version's token economics against the baseline and
  recommend build, defer, or kill.
</objective>
<style>Decision memo with a table.</style>
<tone>Financially skeptical.</tone>
<audience>A Level 4 builder who must defend the multiplier.</audience>
<response_format>
  1) Proposed topology (orchestrator-worker unless justified otherwise) and
  which subtasks are truly independent. 2) Token cost model per run, stated
  as a multiple of baseline, with assumptions itemized. 3) The quality delta
  that would justify the multiple. 4) Recommendation with kill criteria.
</response_format>
<guardrails>
  Mark every estimated number [ASSUMPTION]; do not present modeled costs
  as measured ones.
  Anchor plausibility with the caveat that published multi-agent multipliers
  (~15×) are vendor-self-reported.
  If subtasks are not independent, say the parallel design is invalid rather
  than optimistic.
</guardrails>
```

*What this does:* Forces the Chapter 7 discipline — the orchestra must beat a measured baseline or die.
*Watch out:* The model's cost estimates are [ASSUMPTION] until you replace them with your own telemetry.

## Prompt 6 — The Eval Suite Bootstrapper (AI-Teammate)

```
<context>
  I have an agent nearing production. Task: <TASK>. Here are <N> real
  outputs I have hand-labeled good/bad with one-line reasons.
</context>
<objective>
  Draft a v1 eval suite: rubric, graded test cases, and an LLM-as-judge
  prompt calibrated to my labels.
</objective>
<style>Test plan; concrete.</style>
<tone>Rigorous.</tone>
<audience>A Level 5 engineer instituting "no change ships without passing evals."</audience>
<response_format>
  1) Quality dimensions inferred from my labels. 2) 10–20 test cases spanning
  pass, fail, and edge. 3) The judge prompt with scoring rubric. 4) A
  calibration protocol: where the judge and my labels disagree, and how to
  resolve. 5) What this suite cannot catch.
</response_format>
<guardrails>
  Derive dimensions from my labeled examples, not from generic quality lists.
  State the suite's blind spots explicitly — an eval suite that claims
  completeness is lying.
  Ask one clarifying question at a time if my labels conflict.
</guardrails>
<input_data>{paste labeled outputs here}</input_data>
```

*What this does:* Bootstraps eval-driven development from real error analysis — honoring both sides of the live EDD debate.
*Watch out:* Recalibrate the judge against fresh human labels periodically; judge drift is silent.

## Prompt 7 — The Threat-Model Red-Teamer (AI-Simulator)

```
<context>
  My agent's tools, permissions, and data access: <PASTE_TOOL_LIST_AND_PERMISSIONS>.
  It processes content from: <UNTRUSTED_SOURCES>.
</context>
<objective>
  Run a tabletop red-team for agent-specific attacks: prompt injection,
  tool poisoning, and data exfiltration.
</objective>
<style>Structured tabletop exercise.</style>
<tone>Adversarial within scope.</tone>
<audience>A Level 5 engineer hardening before launch.</audience>
<response_format>
  For each attack class: 1) the most plausible path through MY specific
  tools and sources; 2) what the model would see that my UI would not
  show; 3) the control that blocks it (guardrail, permission cut, HITL
  gate, sandbox); 4) how my traces would reveal an attempt. End with the
  three highest-severity gaps ranked.
</response_format>
<guardrails>
  Describe attack paths at the design level only — no operational exploit
  code or payload strings.
  Every identified gap must ship with its mitigation in the same breath.
  If my permission list is too broad to defend, say "reduce scope" before
  proposing controls.
</guardrails>
```

*What this does:* Turns the Chapter 9 threat vocabulary into a design review of your actual attack surface.
*Watch out:* A tabletop is not a test; schedule real adversarial testing before high-stakes launch.

## Prompt 8 — The 90-Day Climb Planner (AI-Mentor)

```
<context>
  Level Locator results: working level <N>, gap terms <LIST>, missed
  benchmark <IF_ANY>. I can invest <HOURS> focused hours per week.
  My work context: <FUNCTION_AND_CONSTRAINTS>.
</context>
<objective>
  Personalize the KEYSTONE 90-Day Climb Plan (vocabulary/baseline →
  build → prove) to my gaps, hours, and work context, with dated
  weekly outputs.
</objective>
<style>Operating plan; one line per deliverable.</style>
<tone>Direct, accountable.</tone>
<audience>Me, reviewing this every Monday.</audience>
<response_format>
  Twelve weeks, each with: the concrete output, the estimated hours, and
  the definition of done. Weeks 9–12 must include the stress test, the
  build note, and one public presentation of the portfolio artifact.
</response_format>
<guardrails>
  Every week produces an artifact, decision, or named deliverable — no
  "study X" weeks without an output.
  If my available hours cannot cover the plan, cut scope explicitly and
  say what moved to a second quarter — do not compress silently.
  Mark any time estimate [ASSUMPTION].
</guardrails>
```

*What this does:* Converts Chapter 8 from a template into your dated operating plan.
*Watch out:* The plan is only as honest as the Level Locator results you feed it.

---

**Next:** [Ten Common Mistakes](../tens/mistakes.md)
