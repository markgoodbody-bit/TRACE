# Which promise reaches the person?

[Core](TRACE-0.6.8-core-r020.md) · [AI Spine](TRACE-0.6.8-AI-SPINE-r020.md) · TRACE 0.6.8 r020 · 18 December 2026

## A hold, a notice and a choice

Dot’s return gives the desk permission to keep a private opportunity open. The second decision, whether to use it, stays with Mina. The final wording states expiry as a term of this example. It would have to be checked elsewhere. With a notice-only instruction, the desk owes the notice. Loss of the receipt changes what can be claimed. It leaves the desk responsible for checking. Delay, refusal and failure to deliver have different effects.

The [station example](TRACE-0.6.8-AI-SPINE-r020.md#already-asked) uses an inclusive last effective hold at 17:21:20, ten seconds after the opening. Asking again takes at least 21 seconds. A prompt based on the second answer has already lost by eleven seconds before any action time. The verification at 17:21:12 belongs only to the first path. No new assent is owed on either path. These assumptions say nothing about a charge, a change to the terms or a withdrawn request.

## Follow both trays

Build’s return lets each of the two workers see just one of two possible tray orders. With two actions per order each has four rules. Of the sixteen combinations, only two match all four inputs. To see why, fix one worker’s input and vary the other. To agree every time, the other’s output has to be constant. Repeat with roles exchanged. Both can consistently put the circle first, or both last. Only the first rule delivers to the agreed pockets with the given chute. If Vic must commit without seeing the backs, constant actions are all Vic has. Each possible action is wrong on one back order. At best two out of four joint orders deliver both sets. The makers have refused that risk. The service pays two half-minutes of work. Lock precedes the minute for printing and routing. No additional intervention time is implicit.

[The sealed case](TRACE-0.6.8-AI-SPINE-r020.md#sealed-cards) adds a conditional repair. With one correct packet of each kind known to be present and two fixed destinations, only two arrangements remain. Checking which position holds the circle distinguishes them. If there could be two circle packets, that observation can no longer settle the other one. The check assumes a reliable mark on the outside, an authorised worker and enough time before release. It cannot undo exposure or supply missing permission. An uncertain route also defeats a front-only guarantee unless that route is independently checked.

## Follow the instruction through the importer

Codex Windows observed PowerShell 7.6.9 on Windows. The comparison used `Export-Csv -NoTypeInformation -Encoding utf8` followed by `Import-Csv` and `ConvertTo-Json -Compress` followed by `ConvertFrom-Json`. The native check ran the 24 cases twice. The original false value was imported as text in CSV and a Boolean in JSON. In both formats a pending string was truthy. [The scarf](TRACE-0.6.8-AI-SPINE-r020.md#false-ticket) keeps the swatch and stops automatic dyeing while there is still time to honour a verified choice.

The [Python model](../../examples/arrival_r020.py) tests the action on one imported field under the agreed spellings and types. CSV text `True` and JSON Boolean true pass the format test. The other input is an independent current check covering this person, scarf, holder and instruction. Offsets of −1, 0 and +1 second measure verification relative to the inclusive cutoff. The simple truth test would dye in ten of the 24 cases. The scoped check dyes in four. An unresolved instruction keeps the scarf out while the desk checks. The model assumes the verified act can take effect on the tick. This replay tests the decision logic only. Native transfer evidence belongs to Windows.

## When can three jobs look the same?

CC’s return preserves the original result when the observer sees only the reservation. It changes what the observer can actually see. In the [joint view](TRACE-0.6.8-AI-SPINE-r020.md#combined-view) there are three alternative jobs, one of which is performed. The observer knows the alternatives and the schedule. No joint inference is attributed to separate people without a way to combine what they see.

Let $r_i$ be the private ready time, $d_i>0$ the uninterrupted duration and $t_i$ the strict service deadline. A separate worker may wait privately before starting at $s_i ≥ r_i$. Service is visible at completion. A genuine booking hides work in $[0,H)$. After that only whether work is happening and the service time are visible. The instruction and any waiting stay hidden. At integer times, work occupies the minutes from $s_i$ up to but excluding $s_i+d_i$.

**Earliest common finish.** Put $F=\max_i(r_i+d_i)$. If $F ≥ t_i$ for any job, no common finish is timely. Otherwise choose $s_i=F-d_i$. If durations agree the starts also agree, so no room is required under these visibility assumptions.

**Unequal durations.** For any common finish $f$ the latest start is $f-\min_i d_i$. If the room ends earlier than that, a longer job is visibly underway before the shortest starts. Ending the booking at that latest start suffices. Taking the earliest common finish minimises the booking, giving $H=F-\min_i d_i$. If waiting is visible, the worker is staffing the desk or the activity itself differs visibly, test the resulting observations again.

For ready times (1, 2, 2) and durations (4, 3, 1), the earliest common finish is 5 and the room must last to 4. Compared with the two-minute reservation, the service pays for two additional minutes and C waits two more minutes. A different proposal with only service visible can instead change the ready times to (1, 2, 4). Check who can agree to the wait. **Campfire control** — change only C’s deadline to strictly before 4. All three can meet their own deadlines separately, while the earliest common finish fails C. Buying more room cannot fix that.

### What was actually counted

- Campfire repeated CC’s schedule calculation. The supplied formula agreed with brute force in 30,576 groups with a shared deadline. That part takes ready minutes as given. It does not establish availability of a message schedule for each group.
- The [independent check](../../examples/visibility_r020.py) intersects possible visible minute records. Across 6,174 ordered groups it also allows a separate deadline for each job. Ready times are 1 or 2, durations 1 to 3, deadlines 4 to 6, and group size 1 to 3. The formula and scan agreed. The worked four-minute job is checked separately.
- The separate observation count uses three jobs, instruction lengths 1 to 4 fitting the agreed binary schedule, durations 1 to 5 and a common strict deadline from 2 to 9. With natural starts, 12,279 feasible schedules each give nine ordered choices of which pair to compare at message end and at finish. Of the 110,511 comparisons, 36,837 select the same pair. Only **2,031** also match on both observations for that pair. Every such pair matches jointly, by equality of both components. When two different pairs each pass on their own observation, **1,644 of 3,252** comparisons lose both matches together. The full loop count includes comparisons that never met the premises. These counts describe this grid only.

All cases are synthetic. A person can dispute what was agreed, what was observed, or what they received in their own words.
