# What can Ari refuse?

[Worked example](TRACE-0.6.8-AI-SPINE-r020.md#after-a-no) · [Core](TRACE-0.6.8-core-r020.md) · [Run the example](../../examples/after_a_no.py)

**17 December 2026 · Working example for r020.** The room owes Ari a free turn and the maker an accurate proof. Refusing a particular desk changes which route may be used. The people running the room have to keep those promises possible.

## What each person receives

The visible shift note carries the permission itself. It is trusted, current and specific to this turn. A heading alone is compatible with opposite permissions. Jo needs a check before hosting. Jo can still take paid rest or another job under the agreement. No one owes the room a reason for declining. The offer can be made or declined before the block in paid time. If Ari stops halfway, the page is still private and the turn is still free.

Ari needs no desk codes or TRACE vocabulary. A possible private reply after the successful readback is simply

> Your turn is back. You have one available and nothing booked. We didn’t send your details to the shared desk.

That wording relies on the stated records and the dispatcher’s own routing history. If the directory is gone, the agreed fallback in this example lets the duty lead protect the credit against expiry. The response changes.

> We’ve protected your turn from expiry. The balance still shows zero. I’ve passed the correction to the duty lead. I’ll update you here by 15:05. You don’t need to go through the shared desk.

Use that reply only after the protection and handover are confirmed, with that private channel agreed and a named worker able to make the update. The 15:05 update is a further undertaking. It cannot move the 15:00 lock. Report a missed deadline and pursue repair. Preserve the maker’s hold and report its status separately. Do not tell one customer about the other.

## Where the minutes came from

| Fictional paid hour | Before correction time | Who can choose |
|---|---|---|
| [Sam and Kit](TRACE-0.6.8-AI-SPINE-r020.md#whose-time) | Preparation fell from 55 to 35. Five minutes of checking leave 15. The original five-minute reserve was always outside the 55. | Sam under one agreement. The queue under the other. |
| Jo and Ari | A gross 20-minute block now has to fund five minutes of checking and five of cover. The remaining 10 run from 14:45 to 14:55. | Jo by agreement. Hosting also needs permission, Ari’s agreement and actual access. |

Account separately for prior cover, paid discussion, Ari’s time, the customer who waits, and any work moved to the directory or other staff. Here no earlier deadline or mandatory break is displaced. The five minutes are elapsed time. Two fixes consume eight staff-minutes, plus the dispatcher and any lookup. Those resources are separately funded. A single four-minute server cannot do both jobs in five minutes.

## Which information must travel?

Start with [B13](TRACE-0.6.8-AI-SPINE-r020.md#b13), [B16](TRACE-0.6.8-AI-SPINE-r020.md#b16), [FN07](TRACE-0.6.8-AI-SPINE-r020.md#fn07) and [S17](TRACE-0.6.8-AI-SPINE-r020.md#s17). The advance handover is written **before** the answers about the shared desk arrive. One dispatcher sees both answers. For the routing calculation both people ask for correction and authorise their own primary. Each primary is independently one of two desks. All four histories are possible. An independently authorised shared desk can serve either willing person once. One dispatch per job, no guessing, forwarding or retry. For that calculation all claims and ordinary permissions are already checked by 14:55. Only desk identity can require a further lookup.

For each received label and later reply, collect the nonempty set of histories still compatible with them. A guaranteed joint dispatch exists exactly when at least one pair of permitted, timely desks works throughout that set. Necessity follows because the dispatcher has the same evidence throughout. Sufficiency follows by agreeing on such a pair for each possible observation. An empty set means recheck the premises. A timely lookup can split a set. Its cost and what may be disclosed belong in the calculation.

| Replies possible after the handover | Least routing information carried in advance if there is no lookup | Why |
|---|---|---|
| Both will accept the shared desk | 1 bit | Carry M0 or M1. Route Ari to the shared desk. With no distinction neither primary is known and the shared desk has one slot. |
| Either may refuse, even if at most one does | 2 bits | Any two merged histories differ on someone’s primary. Let that person refuse. One instruction cannot select both primaries. Four distinct labels suffice. |
| Both can refuse | 2 bits | The same construction still works. Two primaries can run at once. |

These are fixed-length binary decisions for an agreed code. No code carries the authority, underlying requests, current reference, check time or consent. In particular, seeing a destination does not prove a debit was wrong. Losing the free-turn agreement while retaining both desk codes requires a separate evidence check. Restrict references to the people and jobs that need them.

## The last useful second

From 14:55 there are 300 seconds. Verification, application and readback at a staffed desk take 240. For a strict lock, a necessary lookup must finish in **less than 60 seconds**. A known job starts immediately while the dispatcher checks the other. The directory is current and authorised. It answers one named primary per query, in sequence. Refusals are known before any query.

- With at most one refusal and no route in hand, use the shared desk for a willing person. Query the other primary. One reliable binary answer suffices. The directory still has to know both routes.
- If both may refuse, consider the reply in which both do. With no route in hand, there are four different required pairs. One binary answer has just two outcomes. At 30 seconds per query the second answer comes too late. **One advance bit is necessary and sufficient with one timely binary answer.** Carrying a verified primary is a simple way to supply it. Another is to carry whether the two primary numbers agree and then look up the maker’s number. Both numbers follow. This requires an equally reliable, permitted comparison of the same two records and authority to act on the result. The parity bit can itself reveal private information. Prefer the simpler scoped reference where available.
- If both lookups take 29 seconds each, the second readback finishes at 14:59:58. Two concurrent checks or an authorised joint answer also change the bound. With no service or a 60-second lookup, both primaries must already be distinguishable to guarantee both fixes. A partial fix remains worth making.

The replay tries all 354 encodings of four histories into one to four named labels, including unused labels. With both willing, 0, 4, 36 and 144 succeed. Allow either to refuse and the counts are 0, 0, 0 and 24. The clock test checks 512 combinations of routes, consents, references carried and query times against a separate count of necessary lookups. The demonstration assigns the maker first in a tie. It establishes capacity and timing only. It cannot choose a fair priority in a real shortage.

## A correction route can copy a mistake

[The earlier calculation](r014-notes.md#survival-of-a-condition) assumed a fraction of deficient copies were restored and no intact copies were spoiled. Keep its selection weight 2 and copying fidelity 7/10. Starting from one fifth intact, the next intact share before review is 7/30.

| What survives the organiser | Intact after one constructed round |
|---|---|
| A checked reference repairs 3/10 of the deficient copies | 139/300 |
| No correction, with the same selection weights | 7/30 |
| A reviewer changes 3/10 of the minority towards the majority | 49/300 |

Here the majority rule removes valid conditions. More generally, if the share just after copying is $u$, the fraction of deficient accounts actually repaired is $c$ and the fraction of intact accounts spoiled is $d$, the new share is $u(1-d)+c(1-u)$. Actual restorations have to exceed new losses for review to improve that share. Count people who received a remedy separately. If recognisability also went with Lee, the weight can fall to one. Then copying alone leaves just 7/50 in this round.

The replay also checks CC’s small-room example with exact fractions. Start with five intact copies, weight 2, fidelity 4/5, no restoration. Each round replaces all five, independently conditional on the present share. With $i$ intact, the next count is binomial with five draws and success probability $(4/5)2i/(5+i)$. Zero is absorbing. Every round has at least a $(1/5)^5$ chance of total loss, so eventual loss has probability one. Solving the five first-step equations gives about **27.60 rounds** on average from five. The deterministic large-population limit retains 3/5. Neither number estimates turnover in a print room. Shared failures, new evidence and partial replacement change the model.

## Where the example came from

Codex Windows supplied the browser copy and hosting distinction. CC challenged the survival of the reference and the independence of the weights. Build supplied the two corrections, refusal and advance information bound. Campfire supplied the invitation, combined the decisions and extended the timed lookup to two refusals. The code reconstructs the supplied strings and mathematical cases. No new browser observation, service use, reader comparison or release is claimed.
