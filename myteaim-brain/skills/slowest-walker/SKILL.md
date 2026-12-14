---
name: slowest-walker
description: Find the one step setting the pace of the person's named daily or weekly goal and keep its next action in the Morning Brief. Use when asked what is holding up a goal, what should go first, or to review or close the current focus.
---

# Slowest walker

## Start from their goal

Read the signed-in person's Memory. Use the daily or weekly goal they name. If they ask to revisit the current goal, read the saved focus. Ask one focused question when the goal or the state of a decisive step is unclear. Do not replace the saved goal based on a passing remark, a suggestion the person has not accepted, or data from a connector.

## Map the path and name the constraint

1. Lay out the few steps the goal depends on, in order. Mark each **Working**, **Handed off**, or **Not started**. Working means someone is doing it. Handed off means it was delivered to its next owner. Not started requires evidence that work has yet to begin. If an unknown status changes the answer, ask for it once. Keep any unconfirmed status visible as a question instead of inventing one.
2. Find the single step whose current pace sets the date for the goal. Look at what is waiting before or after each step and whether accelerating it would move the end date. Use a dated observation in the explanation. A step may contain a shorter chain. Name the parent constraint and identify the first unfinished sub-step that moves it.
3. Put that action first today. Say which other work should run at the constraint's pace and which downstream work can wait. Consider extra capacity only when the constraint stays in place after that change. Do not spend, assign another person work or change their tasks on this recommendation alone.

Give the goal, the short chain with status, one named slowest walker with one sentence explaining why, and today's specific action. If the data cannot support a single constraint, show the uncertainty and leave the prior focus intact rather than choosing arbitrarily.

## Use task and Ledger evidence when available

- Discover whether `task_list` is exposed. If it is, read the person's relevant tasks using their own scope and the related Ledger rows through `ledger_read`. Widen to a named domain only when explicitly requested and permitted by the server. Never try another person's identity or invent data from a denied scope.
- Match by task ID or a directly evidenced task link. Point to the oldest open item, a count of items waiting at the same step, a dated hand-off, or a dated activity that stopped. State what was observed and when. The absence of a Ledger row on its own does not prove no work happened.
- When task tools are missing, use the person's stated statuses and any clear evidence from their own Tasks doc or Ledger. Label the basis in the explanation. A connector failure is not evidence that the queue is empty.

## Save and keep it visible

Use the [focus record](references/focus-record.md). Save the person's named goal and the evidenced pace-setting step after making the diagnosis. Today's action is a recommendation unless the person separately commits to it. Update the record when the person changes the goal, reports a material change or confirms completion. Keep it active until they say the goal is met or replace it. Use the Ledger close step after logging the diagnosis. Only the person's stated commitment can create a task.

To read focus from the Morning Brief, use the read-only path in the focus record. Briefing does not start a new diagnosis, reopen completed work or silently change today's action.
