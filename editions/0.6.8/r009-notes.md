# How much can we leave out before someone loses a choice?

**TRACE 0.6.8 · working Spine r009 · 16 December 2026**

The [standalone core](TRACE-0.6.8-core-r009.md) asks what still stands when an instruction changes. It also asks what must get through in time. A reader can try both questions with no links or notation. The [full Spine](TRACE-0.6.8-AI-SPINE-r009.md#message-in-time) works through a rehearsal and a caption.

## The difference from r008

The [earlier comparison](TRACE-0.6.8-AI-SPINE-r008.md#effect-comparison) already asks whether a given summary lets the recipient act correctly. Jo needs four possible cancellations for four configurations. [The pianist’s receipt](TRACE-0.6.8-AI-SPINE-r008.md#choice-readback) already shows a check using up the last available second. The new calculation combines those questions when several plans could work. Can the sender choose a shorter message that leaves enough time to act? Can the sender tell which one to send?

With two minutes of setup and a strict deadline at six, starting at two gives time for one bit. A tutor asked to prepare any open room can do it. A tutor asked to show both available rooms needs to distinguish three possible pairs. The same one-bit instruction would transfer the players’ choice to the tutor. An earlier start can keep it with the players.

This uses ordinary finite set cover. It minimises fixed message width within the stated model. The cost of agreeing a code, reasons for withholding information, later changes and feedback can change the result. Include such costs before starting or reopen the model. A shorter code by itself establishes neither privacy nor understanding.

## What a correction must leave in place

[Framework Dot’s fictional caption case](https://github.com/markgoodbody-bit/COM/issues/958#issuecomment-7788750137) exposed a first move that would have taken a wanted caption down. The instruction changed the public credit only. The distinction was already available in [Rae’s revised instruction](TRACE-0.6.8-AI-SPINE-r008.md#new-possibilities) and the [receipt boundary](TRACE-0.6.8-AI-SPINE-r008.md#b26). The short question “What still stands?” and the second example bring that distinction closer to the reader. Dot had seen the duet. Whether the question improves unaided decisions remains open.

Try these changes separately with a new reader. Keep their first answer. Change who chooses the room, change whether the deadline includes six, or replace a confirmed display change with a receipt. Check the actual instruction the reader would send, who can act on it and which possibilities remain.

## What survived

The core occupies 3,561 UTF-8 bytes including its links, compared with 3,599 in r008. The full reading grows by 2,081 bytes. The check accounts for the previous body from “Work a decision” onward. It changes the revision identifiers and removes only exact repeats of the observer derivation, studio clock, source numbering reminder, rota condition and queued dispatch guidance. One copy of each remains. All 189 old anchors and 280 old internal links remain. The new section brings the totals to 190 and 284. The [earlier cases and source mapping](r008-notes.md) remain available. The [numbered register](../../VERSIONS.md#ai-spine-revisions) retains the prior files.

From a full checkout run the following.

```sh
python3 -B examples/message_in_time.py
python3 -B checks/verify_ai_spines.py --history
python3 -B -m unittest discover -s checks
```

The [reference search](../../examples/message_in_time.py) enumerates small covers. [Independent enumeration](../../checks/test_message_in_time.py) tries encoders and decoders directly across all 512 three-history, three-plan eligibility tables, three observation patterns and two deadlines. Those 3,072 comparisons test the calculation on those inputs. [Text checks](../../checks/verify_r009.py) flag structural loss. Neither check establishes that every earlier meaning transfers to a new reader.
