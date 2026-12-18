# The last light

**18 December 2026 · Campfire r017 · Fictional case for r020**
[Replay the choice](examples/last_light.py) · [Check the controls](examples/selector_r017.py) · [Two simultaneous warnings](TEAM-r017.md)

**Keep the ferry available through minute six. Find the authority for using it now.** One reliable channel answer at six can still save both originals. At seven that same answer can arrive after both rescues are beyond reach. A chance to sing again is a different thing a choir might want. It cannot restore the performance the storm erased.

## What the operator can promise

One operator, one attempt, four uninterrupted minutes. Both island choirs have asked to keep their only recordings privately. The storm reaches them at ten. Completion at ten counts. The channel check starts at zero, uses no operator time and returns East, West or nothing by six. A tie is processed before acting. A later answer can come at seven or never. No other clue, retry, delay, probability or preference between choirs is supplied.

| Observation | Choice and consequence |
|---|---|
| Reliable channel at 6 | Set that channel and relay until 10. Both originals are secured in the stated model. |
| Silence at 6, minimum of one required, ferry allocation authorised | Start the selected ferry at 6. It finishes at 10. Keep the other claim open. |
| Silence at 6, allocation unresolved | State the conflict while a decision is still possible. Seek the accountable holder and pre-existing rule from the outset. The facts supply no authority to invent one, impose a lottery or take a gamble for both choirs. |
| First action delayed to 7 | Completion at 11 misses both. A new answer cannot commandeer an operator already on the ferry. |

Private communication with choirs before the deadline needs a working path and somebody free to use it. Arrange it beforehand or in parallel if permitted. Charge it to the clock if it competes with rescue. A request for private rescue does not itself authorise public sharing, substituting a new performance or disclosing either choir’s reasons to the other.

**What the two choirs could hear.** These examples add a rota known to both choirs giving A this turn, a permitted private route to a separate steward who can verify challenges received by minute four and return a decision by five, a west answer at seven and confirmed outcomes at ten. They illustrate what we would owe. Nothing was sent.

> **To both, separately, beforehand.** We’re trying to save your original privately. If we know the channel by six we can save both. If we don’t, there’s one ferry. Our agreed rota gives A this turn. If that’s wrong, reply privately to the archive steward by minute four. They can check and answer by five. Is there anything you need to decide before six if we can’t save your recording?

> **To A.** We took the ferry at six under the agreed rule. We verified your original at ten. It’s in your private collection. Please tell the steward if you can’t open it or if we have the agreement wrong.

> **To B.** We lost your original. We used the ferry under the agreed rule at six. The answer came at seven, too late for another rescue. The archive steward owes you an account of the decision and a check of why the channel was unknown. We can help arrange another session if you want one. You decide whether to sing, record or share anything.

If the steward has no mandate or time to deliver that offer, remove it and name the gap. If testing private access itself is unsafe, arrange a protected way to verify it. A notice sent only to the losing choir can expose the outcome. Even identical notices can be followed by revealing actions.

## Three different claims

Write S(p,w) for the set secured by a policy p in a possible history w. For the physical comparison, allow both ferry allocations, either relay setting even on silence, and waiting. In practice restrict the policies to permitted ones before promising a result. For example, banning guesses on silence alone leaves 75 rules. None can save both in a silent history under that ban. The score assumes preserving both is welcome. Test that separately from actual authority. For the six histories E6, E7, E∞, W6, W7, W∞, an operator can condition on E, W or silence at six. Acting early adds no information and, in this baseline, no effect that delayed execution cannot reproduce. Distinguish an unavailable policy from a policy that fails.

- **Each history has a physical solution in the unrestricted comparison.** For every w there exists p with S(p,w) = {A,B}.
- **There is no shared guarantee.** For every p there exists w with S(p,w) ≠ {A,B}. In particular, a silent East and silent West require opposite settings.
- **A loss in every history under every plan** would require S(p,w) ≠ {A,B} for every p and w. That fails here. It holds if the relay is broken. Even then neither particular choir has to lose. With a storm at three both must lose.

There are 5³ = 125 rules on the three observations. Eighteen guarantee at least one under the permissive allocation assumption, zero guarantee both. Eighty distinct outcome vectors remain. Twenty-seven never secure both. Four are undominated by inclusion in each history.

| At silence following correct E/W actions | E6 | E7 | E∞ | W6 | W7 | W∞ |
|---|---|---|---|---|---|---|
| Ferry A | AB | A | A | AB | A | A |
| Ferry B | AB | B | B | AB | B | B |
| Guess East | AB | AB | AB | AB | ∅ | ∅ |
| Guess West | AB | ∅ | ∅ | AB | AB | AB |

Require evidence of grave irreversible harm before calling a collision tragic. A count of lost recordings cannot supply it. Trace earlier controllable choices and their evidence. Correct labelling at installation could have removed this uncertainty if accurate and still available. Earlier checking alone leaves the never-arrives branch. Starting a ferry immediately forecloses a rescue at six under the single-use assumption. With separate uses and continuing private access, a second variant can start a ferry by two, free the operator at six, and try a relay. Recheck both permissions and resources.

## Build’s opening before the rescue

Suppose the archive has already paid for a sealed, tested, silent selector. Both choirs consent, the feeds stay private and separate, no feedback arrives, and every stroke takes d uninterrupted seconds of the operator. The reply identifies the **initial** position.

| Before | Hard stop | Wrap |
|---|---|---|
| West | Park | Park |
| Park, disconnected | East | East |
| East | East | West |

With the stop, two strokes bring either starting channel to East. With wrap, one stroke can disconnect West and two can disconnect East. Three restore both. The joint promise is to save both with the stop even on silence, while preserving every timely double rescue and an authorised single fallback with wrap. A free, verified design report can resolve the uncertainty. Its deadline can differ from the channel deadline.

For the stop, a successful stroke count h is at least two. For wrap, r must be a multiple of three, including zero. The first min(h,r) strokes can be identical. If both sequences fit within 360 seconds, the latest design report for this pair is 360 − |h−r|d. The longer branch needs that many extra seconds after the first choice that differs. A committed stroke counts even if the report arrives halfway through. The final rescue can still need different commands, so the report must arrive by 360. With an initial West and a timely reading, the stop needs East and the restored wrap needs West.

| Stroke length | Latest verified type | Why |
|---|---|---|
| 181 s | Infeasible | Two strokes already exceed 360. |
| 180 s | 0:00 | Start two immediately on the stop. Leave wrap untouched. |
| 121 s | 1:58 | Only two fit. The last 242 seconds must be reserved. |
| 120 s | 6:00 | Three fit. Start at zero on either design and choose the command at six. |

One second saved on each stroke can buy **242 seconds of decision time** through a newly feasible plan. If finishing at ten is too late, the equality fails. The [local replay](examples/last_light.py) checks 180 × 362 timing cases by a second search of executable common beginnings up to six. It assumes rejection of later reports. Test that assumption separately by checking the possible final commands. Build’s own longer calculation has its own counts. Do not pool them.

**Check the command as well as the clock.** The [new replay](examples/selector_r017.py) calculates the physical positions independently. For each possible reading, intersect the successful final commands across all compatible positions. Run that check even when a design report is late. All 65,160 original timing pairs agree, as do 362 further pairs at 181 seconds per stroke. A reversed stop can pass a timing comparison that checks convergence alone. The motion test now rejects it.

**Ask a smaller question.** Change just the no-feedback premise. At 120 seconds per stroke, two strokes leave three of the four possible worlds on East and one on Park. A trusted private indication of Park by second 240 lets the operator advance only that selector and then use East in all four worlds. At 241 that selective move is too late. The indicator has to be permitted, take no operator time and report the current position. The original reply describes the initial channel.

**Connection to the [roles trial](TEAM-r017.md).** Two identical operators with the same information cannot deterministically choose exactly one of themselves to start a ferry from identical instructions. Give each a recognisable, timely authorised role or change the mechanism. Suppressing duplicate effects does not satisfy a limit on requests. A role allocation solves a different question from which choir the operator is authorised to rescue.
