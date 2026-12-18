# Where do the offcuts go?

**TRACE · Print room and handover · Working example**

[Print room](https://pleasestartfromhere.com/read/TRACE-0.6.8-AI-SPINE-r020.md#make-room) · [Model](examples/room_r017.py) · [Capacity checks](examples/capacity_r017.py)

One room can make space by sending its offcuts to the next. Follow the material until there is space for the next job, and follow each promise until someone can act on it.

## The portable calculation

Fix a boundary, a period and a unit. Choose one stock, such as kilograms of a specified material. In an interval, let A be arrivals, G generation within this stock class, D departures and C conversion out of this class.

$$
S_{t+1}=S_t+A_t+G_t-D_t-C_t,\qquad 0\le S_t\le K_t.
$$

Split the interval at each event that could violate a limit. Count only actual flows. A refused transfer stays at source if the material never left. A dispatch followed by silence needs a transit or unresolved location entry. Reserve room before moving if the operation requires it. Include rate limits, effort, clean-up time and other work that uses the same people. Do not silently cap S at K. Record what was stopped, spilled or diverted, its destination and its cost.

For a fixed plan with identical places and a constant limit K, count occupied places S and other places already reserved exclusively R at every event, including the opening. A load arriving in its reserved place converts R to S in the same step. Count that place once. The extra space for that plan is max(0, max over events of (S + R) − K). Keep reservations out of material totals. Use the proposed path before clipping or blocking. Other constraints and different plans need their own checks.

A full six-place receiver books two incoming units now. A collector takes two halfway through the trip. Six would hold the material at every instant, yet the booking requires eight at the start. Collect first and six suffice. [Replay the two orders](examples/capacity_r017.py). A single place booked for whichever of two passengers travels counts once under a binding shared agreement. Two seats already blocked separately count twice until one is released.

For a cycle of N events with a persistent positive net addition g per cycle, stock after n cycles is S₀ + ng until a constraint changes the process. Capacity alone buys time. Zero net addition still allows an earlier peak to breach the limit.

Transfers internal to a wider boundary cancel only when the same quantity, route and period reconcile, including stock travelling between locations. Transformation changes the stock class. Track its outputs. Aggregate mass balance needs all relevant inputs and outputs, including water and gases. A useful application of [material flow accounting](https://ec.europa.eu/eurostat/en/web/environment/information-data/material-flows-resource-productivity) needs no new universal law.

## One paid print room, two horizons

Two promised jobs finish at minutes 2 and 4. Each adds three units of offcuts. A one-minute move needs two available spaces at the receiver from its start. One paid handler is available. A different authorised collector removes two units at 3 to a confirmed recovery process. Finish moves first on a tie. Collect before starting a new move at minute 3. Account for production on its due tick. Each container holds one stock type. All levels below are in units of material.

| Elapsed minute | Event | Press, limit 8 | Receiver, limit 6 | Collected beyond the room |
|---|---|---:|---:|---:|
| 0 | Initial | 6 | 4 | 0 |
| 1 | Start transfer | 6 | 4 | 0 |
| 2 | Transfer finishes, first job finishes | 7 | 6 | 0 |
| 3 | Collector takes two, start transfer | 7 | 4 | 2 |
| 4 | Transfer finishes, second job finishes | 8 | 6 | 2 |

The initial ten plus six generated equals sixteen accounted for. The room gained four. Both bookings work. An identical next round cannot start from the same promise. Of 16 schedules with starts at whole minutes 0 through 3, the two feasible ones start at {0,3} and {1,3}.

**One changed fact.** Move collection to 4. The receiving spaces are unavailable at 3. The press would reach 10 at 4. Its limit is 8. Before booking, offer only what can be delivered. If both jobs are already owed, either one still fits alone. Keep the available slot open while the responsible organiser checks priority, tells those affected privately and seeks an agreed repair for the other. The model gives no rule for choosing whose work to defer. A guaranteed vehicle arriving by the last minute still arrives too late for loading.

**A better future available in this example.** Suppose the makers have tested and accepted a different layout that produces one unit per job with the same output quality, time and cost. Move two at 1–2 and collect two at 3. At 4 the press is back to six, the receiver to four. We can repeat this cycle under the stated conditions. The collector still takes two per cycle. For fifty cycles that is one hundred units elsewhere. Recheck downstream capacity, funding, labour and the fate of the output. The script assumes those conditions and tests room levels. If offcuts were another maker’s promised supply, reducing them could foreclose a different aim.

## Move the boundary again

| Setting | What accumulates | Useful move | How to catch a false success |
|---|---|---|---|
| Animal and habitat | Material inside the animal, then in a particular place | Follow where the animal can go and what receives the material | Test species and habitat assumptions. Human voluntary timing cannot be projected onto every animal. |
| Ecology | Organic material in one place, nutrients and other outputs elsewhere | Follow decomposition, uptake, emissions and receiving rates | A usable input under one set of conditions can accumulate under others. Check the actual process, as in [composting](https://www.epa.gov/sustainable-management-food/approaches-composting). |
| Household and care | Unfinished cleaning, work and interrupted rest | Put the time, means and willing cover in the plan | Ask who can stop and recover. One quiet household member may be doing all the clearing. |
| Team or service | Jobs by stage, unique unresolved promises, age of oldest case | Give a successor capacity, permission and a way to verify the result | Reconcile the sending and receiving queues. One person’s empty list can be another person’s unpaid shift. |
| AI | Working context, duplicates, stale assumptions, outstanding decisions | Keep a compact, permitted route back to the facts that can change a decision. Retire stale working copies. | Remove the organiser. Try the correction, including a refusal, before hardening. Distinguish missing evidence from a negative answer. |
| City or supply chain | Material, storage, emissions, deferred maintenance and exposure by place | Prevent avoidable production, support workers and fund a safe onward route | Follow receipts to the actual outcome. A cleaner district may have exported exposure or future work. |

People, disagreement, grief and difference are never the material to be cleared. The comparison concerns the conditions that let people keep acting. Human care can create new capacity. An organism’s regulation cannot give an institution permission to remove a member or silence dissent.

## Where the analogy breaks

1. **A promise.** Under the example contract one accepted correction keeps its identity through a transfer. The sender remains responsible until confirmed acceptance. A transfer can change who owes the act. Only a verified remedy closes that case in this model. A challenge can reopen it. Here the last holder stays responsible until another accepts. The person challenging it does not take that duty by speaking up. Other contracts can create several duties or end one by agreement. Do not assume conserved moral debt.
2. **A record.** Copying can leave two documents about one obligation. Deleting both can leave the obligation intact and the means to honour it lost. A record may also create exposure. Name the justified purpose, restricted holder, expiry and correction action. Keep only permitted distinctions. If the agreement forbids retention, honour it. Find an authorised alternative early or state the resulting gap.
3. **An effect.** Restoring a booking cannot return an afternoon already missed. For a person present on both paths compare one specified effect with waiting at the same horizon. If the person or evidence is missing, leave the comparison open. Keep different burdens and gains separate.

### Can we forget this safely?

Use four originals, (A or B route) × (unrelated private bit 0 or 1). Only the route determines the authorised correction in this test. For each identical retained view intersect the sets of permitted timely actions for all compatible originals. If the intersection is empty the view cannot support that guarantee. Test arrangements with multiple people jointly. A reference has to resolve to something adequate in time.

| Saved view | Right decision always recoverable? | Hides the separate bit given the route? |
|---|---|---|
| Everything | Yes | No |
| Nothing | No | Yes |
| Unrelated bit alone | No | No |
| Restricted route alone | Yes | Yes |

A route alone fails if the terms, affected person, authority or requested outcome also vary and matter. In [Ari’s earlier case](https://pleasestartfromhere.com/read/TRACE-0.6.8-AI-SPINE-r020.md#after-a-no) the promise itself must remain verifiable. Hiding the bit in this toy table gives no broad privacy guarantee. Even the act of asking for a replacement can identify a protected state, as in the morning delayed-original study. Test what a bystander sees during the lookup **and the remedy**. A late source can support later accountability while missing prevention.

### Two correct checks, one wrong loading list

A Windows return distinguished a verified entry from a verified handover. Both claim codes were valid. Their filenames collided on the tested directory. A later write invalidated the first result. Exclusive creation catches a collision and leaves a second job due. Encoding each ASCII code as hex gave distinct names here. Recheck both instructions from the receiver’s view after the last change, in time to repair them. [The replay](examples/handover_r017.py) models those rules in memory. It cannot establish the behaviour of another directory.

This also matters when clearing records. If desk A deletes its copy relying on B, and B does the same relying on A, each check alone looks safe. Test the combined plan. Where permitted, agree who holds the necessary direction until it has been used. Respect expiry and account for any remaining gap.

**Keep the earlier opportunity when it is safe.** In Dot’s counterexample, a volunteer can infer a private correction from a special trip. Keep stops, timing and handling identical to a round that runs anyway, with subsequent use and notices private. Now an 11:54 delivery preserves Mae’s choice of an 11:56 proof desk. Only the 11:58 round is safe in the special-trip case. Both meet the 11:59 private deadline under the one-minute assumption. Test fulfilment, disclosure and the earlier choice separately. Seeing the slot, message or visit can change the answer. A pair of timestamps can reveal what either timestamp alone hides. Equal sets of observations do not establish equal probabilities.
