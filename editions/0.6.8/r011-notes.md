# Can each person act on what they know in time?

**TRACE 0.6.8 · working Spine r011 · 17 December 2026**

[Standalone core](TRACE-0.6.8-core-r011.md) · [Two desks, one call](TRACE-0.6.8-AI-SPINE-r011.md#one-call) · [Runnable example](../../examples/one_call.py)

Noor wants to take part in a reading. One agreed call can bring Noor in. Two well-meaning people could ring at once. What would let them keep the offer without making Noor manage the handover?

## What changed from r010?

The [earlier plan test](TRACE-0.6.8-AI-SPINE-r010.md#keeping-the-choice) already requires the same act when timely observations agree. The [rota](TRACE-0.6.8-AI-SPINE-r010.md#hold-coverage) puts one sender in that position. The [card](TRACE-0.6.8-AI-SPINE-r010.md#received-choice) tests a recipient’s possible readings. The [shadow scene](TRACE-0.6.8-AI-SPINE-r010.md#shadow-scene) checks who can cover a shift.

Here two people make the final decision separately. Pool their screens and there is a solution in every row. Check each pair of rows and it still looks possible. Each pair has a rule of its own.

| Two rows retained | A rule for those rows |
| --- | --- |
| A alone, both | A calls. B stands down. |
| B alone, both | B calls. A stands down. |
| A alone, B alone | Each calls if their own phone works. |

No single pair of local rules covers all three. For two people sharing exactly one act, follow the chain of histories that look alike to one or the other. Every link fixes the same caller at both ends. Any chain from “only A may act” to “only B may act” is enough to disprove a guarantee. With no such chain and no row lacking a caller, the [calculation](../../examples/one_call.py) supplies a decision table for each desk.

## Where a correction helps

Under the assumed transfer agreement A calls when ready. B needs to distinguish “only B can call” from “both can call” only when B’s own phone works. An authorised transfer received before the setup decision cuts the link that mattered. A display in another office helps only if someone there can affect this decision in time. A late receipt can still help explain a missed attempt.

If a transfer can be lost, waiting for one can prevent a duplicate and leave Noor without a call. Admit that risk while there is time to offer another route. An agreed operator able to combine both requests before dialling changes the available actions. A tidy register after the fact cannot undo an interruption. Keep the independent text delivery and check whether Noor actually joined.

**Limits.** Eligibility includes willingness, capacity and authority for this job. The tables assume a fixed, complete set of possible histories, a shared rule agreed beforehand, stable phones, one final simultaneous choice and no new evidence during setup. The example protects one attempt. There is no guarantee of a conversation. Revisit the plan if consent changes. With three people one person’s decision to stand down can leave two others free to decide. The two-person test would reject some plans that work. No frequency, fairness ranking or reader benefit follows from counting tables.

## Replay

From a full checkout run the following.

```sh
python3 -B examples/one_call.py
python3 -B checks/test_one_call.py
python3 -B checks/test_one_call.py --wide
python3 -B checks/verify_ai_spines.py --history
```

[Direct search](../../checks/test_one_call.py) tries every pair of call-or-wait rules until one works or all fail. It also checks each returned plan or conflicting chain. The small run covers 15,624 nonempty tables with two possible views at A and three at B. Each cell can be absent or have any of four eligible sets, including nobody. The wider run uses three views each. Every present cell then has at least one eligible caller. Out of 262,143 nonempty tables, 40,113 admit local rules and 222,030 do not. Both calculations agree throughout those finite ranges. The two runs use overlapping models.

The [source check](../../checks/verify_r011.py) reverses the question, link, worked case and revision identifiers to recover r010 byte for byte. The core grows by 66 bytes to 3,658. The full Spine grows by 3,212 bytes to 204,478. All 194 previous anchors and 291 local links remain. [Earlier cases and checks](r010-notes.md)

For a fresh reader, keep the desks’ views separate. Ask what each would do at the cutoff and what Noor can still count on. Vary a lost transfer, a late receipt and a common operator independently. Score the promise, the attempt and the later report separately.
