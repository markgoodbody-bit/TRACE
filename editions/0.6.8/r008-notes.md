# What can the next reader recover?

**TRACE 0.6.8 · working Spine r008 · 16 December 2026**

The [standalone core](TRACE-0.6.8-core-r008.md) is the opening of the [full Spine](TRACE-0.6.8-AI-SPINE-r008.md) with its links redirected. A reader can decline TRACE, use their own language or bring a counterexample. The links let a reader go further. The core contains the small model, assumptions, failure case and route back to a decision.

## Translating the operations

[The early glyph table](../../TRACE.md#33-core-glyphs) gives typed symbols and plain aliases. The [selective loop](TRACE-0.6.8-AI-SPINE-r008.md#b05) gives the new reader the observation, selection, transition and return in one place. The [short AI reading](https://github.com/markgoodbody-bit/TRACE/blob/77564889db3534433b91e86c8eaf1213bc4c8ef8/working/ai-first/TRACE.md#zoom) carries ζ⁺ and ζ⁻ forward. The core makes both moves available offline. Refinement and compression can both lose information.

ΔH in this opening is a local comparison for a specified harm. State the person, measure, unit, baseline and horizon before computing it. An extra ten minutes waiting for one person does not cancel another person's lost chance to play. If a quantity lacks support, give the conditions in words. The [comparison of plans](TRACE-0.6.8-AI-SPINE-r008.md#fn02) retains other prospects and burdens.

The notation is a reading aid. The Python examples execute bounded calculations. An implementation that accepts arbitrary TRACE descriptions or translates between arbitrary systems remains open.

## What changes when the observer is part of the situation?

If the only reply route is closed, both a willing responder and a person who would stay silent produce the same observation. The observer can identify the lost opportunity in this model. The missing answer remains open. If a reply can also be lost in transit, the set of possible explanations expands even for an open route. [Derivation and limits](TRACE-0.6.8-AI-SPINE-r008.md#forecast-replay)

The studio handover asks whether the missing distinction can still be recovered. A desk that needs to check seconds has 59 whole seconds to look up the receipt and keep both actions possible. At 60 it cannot guarantee completing a booking. An honest update and the track are still due. [Worked example](TRACE-0.6.8-AI-SPINE-r008.md#choice-readback)

## Reading the earlier cases through r008

| Earlier question | Where to look | What would be lost in a shorter account? |
| --- | --- | --- |
| Can the first reader choose how to respond? | [0.6.6 outline](../0.6.6/TRACE-0.6.6-AI-SPINE-r001.md) · [Invitation](TRACE-0.6.8-AI-SPINE-r008.md#s08) | Reading confers no commitment. A new question or a refusal can be the whole response. |
| Does eligibility establish a filing? | [Earlier correction](../0.6.6/TRACE-0.6.6-AI-SPINE-r003.md#b35) · [Musician](TRACE-0.6.8-AI-SPINE-r008.md#b35) | An answer at 11:53 leaves six minutes to file before noon. The musician can still decline. |
| What does a repair record establish? | [0.6.7](../0.6.7/TRACE-0.6.7-AI-SPINE-r001.md#b03) · [Aperture](TRACE-0.6.8-AI-SPINE-r008.md#b03) | Seeing the portal entry leaves the room’s condition open. |
| Can everyone use a slot? | [r001](TRACE-0.6.8-AI-SPINE-r001.md#m07) · [Shared capacity](TRACE-0.6.8-AI-SPINE-r008.md#m07) | Two people needing the same phone slot cannot both use it. Check whether the joint timetable can hold. |
| What did a workaround deliver? | [r002](TRACE-0.6.8-AI-SPINE-r002.md#b01) · [Navigation](TRACE-0.6.8-AI-SPINE-r008.md#b01) | Receiving a page leaves the chance to make it open. Keep the original aim alongside a later change. |
| What is the latest choice? | [r003](TRACE-0.6.8-AI-SPINE-r003.md#b15) · [Clocks](TRACE-0.6.8-AI-SPINE-r008.md#b15) | Work back through preparation and use. Check whether equality counts at each step. |
| Was every route held? | [r004](TRACE-0.6.8-AI-SPINE-r004.md#hold-coverage) · [Coverage](TRACE-0.6.8-AI-SPINE-r008.md#hold-coverage) | A hold on the primary route leaves the fallback open. |
| What could the learner discover? | [r005](TRACE-0.6.8-AI-SPINE-r005.md#hope-at-the-workshop) · [Hope](TRACE-0.6.8-AI-SPINE-r008.md#hope-at-the-workshop) | A learner who got an answer and a learner denied a first turn may both skip the next class. |
| What survives a change of mind? | [r006](TRACE-0.6.8-AI-SPINE-r006.md#new-possibilities) · [Joint choices](TRACE-0.6.8-AI-SPINE-r008.md#new-possibilities) | Rae can decline the engineer and still need the cart. Two players can decline a duet and keep their solo turns. |
| Can our selection rule create its own evidence? | [r007](TRACE-0.6.8-AI-SPINE-r007.md#forecast-replay) · [Observer and forecast](TRACE-0.6.8-AI-SPINE-r008.md#forecast-replay) | Non-booking may include an unprocessed yes. If B depends on C, changing C’s access can reopen both choices. |

## Where to check for loss

The first short draft dropped the direct route to hope. A later cut dropped the change of viewpoint. Both are back in the core. In the numbered body, r008 changes eight passages after the introductory material. B07 clarifies when a switch can still finish. B37 allows receipt and interest to vary together. The workshop case, FN06 and the forecast derivation distinguish access, choice and completion and state the information assumptions. The plan comparison keeps undelivered work visible. The new possibilities and offer sections check joint support and who receives which terms in time. The other 181 anchored passages match r007 exactly.

Source numbers travel with their edition. For example [0.6.6 R13](../0.6.6/TRACE-0.6.6-AI-SPINE-r004.md#r13) leads to the 0.4 source at [0.6.8 R14](TRACE-0.6.8-AI-SPINE-r008.md#r14). The 0.6.7 lesson entered at R11. The check matches unchanged addresses after that shift and distinguishes edition-specific branches. The [register](../../VERSIONS.md#ai-spine-revisions) retains the earlier copies. Matching an address says nothing about the current contents of a moving branch.

From the repository root, run `python3 -B checks/verify_ai_spines.py --history` in a full checkout and `python3 -B -m unittest discover -s checks`. The checks compare text, local destinations, historical examples and stipulated calculations. A separate [older review ledger](../../research/trace-0.6-foundations/build-reconstruction/SEMANTIC-REVIEW.md) records the source comparisons for the reconstruction. These checks cannot establish that every historical meaning survives or that a new reader benefits. The [three matched pairs](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7788237076) used an earlier trial. Test r008 on an unfamiliar decision with the links unavailable, keeping the reader's first words.
