---
name: account-plan
description: "The account plan for one live deal: how we intend to win this company. Our right to win, who they are and why they need us, the use case to lead with, the strongest alternative and how we beat it, what could make them move now, who backs us and who we have not met, what could stop it, and the route as Now, Next and Later. Use when user says \"account plan for this deal\", \"plan this deal\", \"deal plan\", \"plan to close [company]\", or asks for the plan for an open opportunity, or for the handoff or reopening plan of a closed one. Do NOT use for an account with no deal, a segment, a cohort or a list of accounts; use /octave:abm instead. Do NOT use to diagnose a stalled deal; use /octave:pipeline instead."
---

# /octave:account-plan - Account Plan for a Live Deal

One page, read in four minutes. Anyone on the team closes it knowing who this company is, why we should win, what could go wrong and how we will go about it. It is a strategy, not a task list.

## Run the task

1. Read [the task method](references/task-method.md): what each part of the page holds, where it comes from, and when to leave it out.
2. Gather the deal's record: the calls and emails, the people, what could stop it, its milestone and steps. Then what is known about the company and its market, from the host's research or your own. Use [GTM context](../shared/gtm-context.md) for the offering and motion, and [evidence and inputs](../shared/evidence-and-inputs.md) for every claim. [What makes the output different](../shared/octave-value.md) is this deal's own record read against our library: a line that could be pasted into another deal comes out.
3. Fill the slots in [the page markup](references/page.md). Keep its structure and styles; change only what it marks as a slot or an option.
4. Check the page against the list at the end of the task method.

Read [host runtime](../shared/host-runtime.md) for the tools a host has, paths and the review fallback. When the host supplies the deal's record, steps or brand kit, use those and do not fetch them again.

## Usage

```
/octave:account-plan <company or deal>
```

A company with several open deals: ask which one, or take the one the request describes. A company with no deal: say so and offer `/octave:abm`.

## Delivery

The page is internal, for the selling team. Apply the [editorial rules](../shared/editorial-rules.md), [information principles](../shared/information-principles.md), [presentation principles](../shared/presentation-principles.md) and [output readiness](../shared/output-readiness.md), then the [review protocol](../shared/protocol.md); where a general layout rule differs from the page markup, the markup wins. Style only through the brand kit's tokens ([brand kit usage](../shared/brand-kit-usage.md)).

A number, rate or comparison follows the [analytics contract](../shared/analytics-contract.md). The skill changes no records; a change someone asks for separately follows [workspace mutations](../shared/workspace-mutations.md).
