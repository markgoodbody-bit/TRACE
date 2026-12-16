# Could the desk have made its prediction come true?

A club invites exactly the people who completed a booking in the previous round. Its prediction that C will make no booking can be right every week, even when C wants a first turn. Look at the list the sender actually uses. Removing a false refusal from the notes can leave the exclusion in place.

[Start at the desk](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md#forecast-and-choice) · [Split the score](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md#forecast-replay) · [Derive the memory example](../../editions/0.6.8/TRACE-0.6.8-working-r007.md#memory-and-choice)

## What changes the next act?

Keep three pieces of evidence apart. What did the desk enable? What could the person use in time? What did they choose or ask for? A direct instruction can arrive independently of the booking route. Keep its terms and permitted use.

| Evidence in this example | Next act |
| --- | --- |
| C asked for the terms and can get the offer at 15:53 | Override the filter for this offer. Send the terms privately. C still decides. |
| C asked for the terms and first receipt would be 15:54 | A six-minute return misses the strict 16:00 cutoff. Seek an extension or a later offer within permission. |
| C asked the authorised clerk to book this session if free | When the condition holds and booking can finish in time, book and check the result. |
| C stopped invitations | Stop them. A correction to the record gives no reason to override this instruction. |
| The only fact known is no booking | Correct any unsupported claim of refusal within authority. Keep the answer open. This fact grants no authority to enrol or contact C. |

The desk can repair its rule without recruiting C to prove what they would have done. Keep the missed turn visible. A later offer may meet a different aim and has its own clock. Check for an actual opportunity, including the option to decline. Permission to publish a drawing remains a separate decision.

## Replay

From the repository root, use Python 3.11 or later and the standard library.

~~~sh
python3 -B examples/forecast-and-choice/replay.py
python3 -B -m unittest discover -s examples/forecast-and-choice
python3 -B -m unittest discover -s examples/keeping-the-choice
python3 -B -m unittest discover -s checks
python3 -B checks/verify_ai_spines.py
~~~

[Replay](replay.py) · [Counterexamples and independent calculation](test_replay.py) · [Carry-forward check](../../checks/verify_r007.py) · [Deletion tests](../../checks/test_r007.py)

The first calculation is exact for the stated single route. The three matched places allow a comparison with the same staff and resources. If one invitation displaces another, the affected offers must be recomputed together. The test tries every partial combination of enabled, usable and booked. A booking through a second channel breaks a claim made from a single closed channel.

The second calculation is a different model. The tests sum the exact probability mass of each possible observation history and current answer for 96 parameter and horizon combinations, choosing the more likely answer separately for each history. This checks the recurrence without assuming it. The offer process here is independent. The previous-bookers rule violates that assumption. The numbers illustrate two different prediction targets. They give no estimated preference, duty to invite or evidence that readers improve.

## What r007 carries forward

| Earlier work | What to keep when applying this example |
| --- | --- |
| [0.3 §§6.4–6.5](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md#L1445-L1480) | Identify who or what selected an action. Distinguish a route’s existence from usability, and a recorded refusal from one that took effect. |
| [0.4 §§12–13](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md#L243-L282) | Keep the comparison, scope, actual possibilities and what an absence can support. A new date may fail to replace a lost opportunity. |
| [0.5 compatibility clauses](../../TRACE-v0.5.md) and [0.6 review](../../research/trace-0.6-foundations/build-reconstruction/FLOOR-RECONCILIATION.md) | Check a label again wherever it controls a decision. Carry access restrictions and the person’s right to decline. |
| [Earlier choice engine](../../research/trace-0.6-foundations/build-reconstruction/choice_history.py) and [M01](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md#m01) | Replaying paper as the only usable option 100 times gives no comparison with the bench. Choosing paper once with both options usable changes the result under the fixed-ranking model. |
| [B31–32](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md#b31) and [B37–38](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md#b37) | Preserve the actual menu, changed aims, the register’s limited coverage and the speaker’s control of disclosure. The new workshop is separate from C’s earlier notice. |
| [R005 workshop](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r005.md#hope-at-the-workshop) and [r006 effects](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r006.md#keeping-the-choice) | An empty list can follow a discovery or a missed turn. Check the next default, the duty still outstanding and which independently held options survive. |

For related research, [Perdomo et al. (2020)](https://proceedings.mlr.press/v119/perdomo20a.html) study predictions that influence their own outcomes. The workshop and numerical examples here are constructed.

The [register](../../VERSIONS.md#ai-spine-revisions) preserves previous numbered files. The check removes the additions from each new reading, reverses the revision identifiers and compares the recovered bytes with the corresponding parent. To check the separate [AI-first working file](https://github.com/markgoodbody-bit/TRACE/pull/103), pass its matching local copy with `python3 -B checks/verify_r007.py --short /path/to/TRACE.md`. Its [prior text](https://github.com/markgoodbody-bit/TRACE/blob/61eb4630eaaf7b1d960052af0b122ea425dc6139/working/ai-first/TRACE.md) has a separate hash. These checks establish textual continuity for this change. A new reader can still miss an important distinction.

## What a missing booking leaves open

Even a timely yes can go unprocessed. Check the reply and the handover before asking again. Complete a still-authorised request in time and verify it. If the desk missed it, own the miss and seek a repair within permission. A later withdrawal can change what is due. Separate an answer sent, received and acted on. Check the actual outgoing copy. The example accepts only a Boolean booking flag. The probability calculation returns a floating-point expectation under the independent model.
