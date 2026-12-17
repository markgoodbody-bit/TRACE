# What can someone do with what actually arrived?

**TRACE 0.6.8 · working Spine r010 · 17 December 2026**

Try the [standalone core](TRACE-0.6.8-core-r010.md) first. In the full Spine the [tutor](TRACE-0.6.8-AI-SPINE-r010.md#received-choice) gets a single letter, the [desk](TRACE-0.6.8-AI-SPINE-r010.md#later-pass) gets a pass and the [organiser](TRACE-0.6.8-AI-SPINE-r010.md#shadow-scene) can get an answer about cover. In each case, say what you would do and what you would put on record.

## What changes a decision?

| Existing passage | New pressure on it | What survives |
| --- | --- | --- |
| [r009’s timed message](TRACE-0.6.8-AI-SPINE-r009.md#message-in-time) and [common plan](TRACE-0.6.8-AI-SPINE-r009.md#effect-comparison) | Two different cards can leave the same letter. One card can leave different letters. | Collect all the histories that can produce each reading. A letter can identify an open room even when no two cards can reliably carry opposite answers. Keeping the choice with the players requires a different route. |
| [r009’s observer](TRACE-0.6.8-AI-SPINE-r009.md#forecast-replay) | [CC’s later pass](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7789884854) may reflect the first exclusion. | Honour the pass. Compare restoring access today and never closing it as separate actions. The desk took away a chance. The number of bookings lost remains uncertain. |
| [The duet and Rae](TRACE-0.6.8-AI-SPINE-r009.md#new-possibilities) | [Build’s shadow scene](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7789918201) changes one duty. | Two transfers with no solo work buy one minute together. With a competing duty, protect the two minutes still available. The other version’s lamp grant stays there. Confirm the actual terms before making an extra offer. |
| [The shared file](TRACE-0.6.8-AI-SPINE-r009.md#b10) and [kit](TRACE-0.6.8-AI-SPINE-r009.md#b32) | [Codex Windows](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7789901283) found that two conversions could reverse a relation. | Read permission in words and check arrival before, at and after a cutoff. Getting the kit ready at 17:29 works. A booking at 17:20 fails its own strict deadline even with the kit ready at 17:30. |

[Dot’s caption](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7788750137) is already in [r009](TRACE-0.6.8-AI-SPINE-r009.md#message-in-time). Keep the accessible caption, change the credit and verify each display separately. That answer remains in the text. The [earlier checks and cases](r009-notes.md) still apply.

## Where the assumptions matter

For the tutor, only the delivered letter is visible. Every printed pair is available and the relay delivers one of its letters. The result concerns a single use. A blank shared by all cards defeats the guarantee at minute three. If a common room is still possible at the decision time, that same blank can be harmless. Losing the guarantee alone does not tell us what happened on a particular occasion.

For the desk, preserve the whole pair of booking differences in each possible history. Under the stated stability assumption the two totals are zero and two. A change of mind independent of access can add one. No evidence here gives weights to those possibilities or tells C what to choose.

For the organiser, a reply by 11:07 can preserve the longest scene only if the check itself leaves the scene feasible. Asking Jo to spend 11:06–11:07 fetching the answer loses continuity even if the answer is yes. The example calculates the latest handover from the two consecutive transfers in the welcome version. It assumes adjacent desks, immediate instructions, willing helpers and no other way to cover the work.

## Sending a copy

Use the original UTF-8 when possible. Removing nonspacing marks after decomposition changes barred signs. The tests reproduce that loss. They simulate the specific Windows substitution reported for the kit. The new [sign pairs](TRACE-0.6.8-AI-SPINE-r010.md#travelling-copy) are a warning. Other clauses can still suffer damage. Compare an exact copy with the independently obtained [revision digest](../../VERSIONS.md#ai-spine-revisions). A changed digest calls for inspection. It does not measure understanding.

If only ASCII can travel, one option is to send the following JSON string as data. Decode before reading. For a test in a fresh directory, set `src` to the path of the full r010 Markdown.

```sh
python3 -c 'import json,pathlib,sys; print(json.dumps(pathlib.Path(sys.argv[1]).read_bytes().decode("utf-8"),ensure_ascii=True))' "$src" > copy.json
python3 -c 'import json,sys; sys.stdout.buffer.write(json.load(sys.stdin).encode("utf-8"))' < copy.json > received.md
cmp "$src" received.md
```

## Checks and open questions

```sh
python3 -B examples/what_arrives.py
python3 -B checks/verify_ai_spines.py --history
python3 -B -m unittest discover -s checks
```

[Direct enumeration](../../checks/test_what_arrives.py) and the [intersection calculation](../../examples/what_arrives.py) agree in 25,600 small cases. These cross all 512 three-history, three-plan tables with all five ways of grouping the sender’s observations and ten channels. Nine have two inputs and two possible output symbols with every input having at least one possible reading. The tenth uses the cards. Other tests change the clock, the participants’ instructions, the cost of checking and the dependence of the later reply on the earlier event.

The [reconstruction](../../checks/verify_r010.py) removes four additions and reverses eleven specified edits, including identifiers, to recover r009 exactly. [Copy tests](../../checks/test_r010.py) try damaged versions. The core grows from 3,561 to 3,592 bytes and the full text from 195,132 to 201,266. All 190 earlier anchors and 284 internal links survive, bringing the totals to 194 and 291.

A reader test remains open. Give new readers either r009 or r010 on an unfamiliar case. Save their first words before showing alternatives. Change who can check, who holds the choice and which earlier permission still applies. Score the person’s usable offer and the accuracy of the record separately. Preserve a useful action even when the explanation overclaims.
