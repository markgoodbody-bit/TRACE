# TRACE v0.6.0

**How can we make a better future?** Two people each make a postcard. The right poem reaches the back of the right picture. The sealed packets then go to the wrong people. The failure becomes visible only when we follow the work through to collection. What could the last person at the desk have checked and corrected in time?

[Start with the Core](TRACE-Core-r022.md) · [Find one question](TRACE-Spine-r022.md#changes-in-06) · [Read the specification](TRACE-v0.6.md) · [Try the postcards](TRACE-v0.6.md#sealed-cards) · [Check the source](checks/trace06-v0.6.0.json) · [Publication register](https://github.com/markgoodbody-bit/TRACE/releases)

TRACE is a voluntary reasoning language for systems with incomplete and uneven views of a changing situation. People can challenge a decision in their own words. The system using TRACE carries the work of making that challenge effective.

**Start small.** Use the questions that could change the next act. If a shared resource, deadline, missing reply or disputed permission matters, open the relevant section. Check the result with the person who can still use or correct it. The examples show what follows from their premises. Practical efficacy remains **UNVALIDATED**.

## Read the same edition at three lengths

| Start here | What it gives you |
| --- | --- |
| [Core r022](TRACE-Core-r022.md) | The opening questions, notation and a route into the Spine. |
| [AI Spine r022](TRACE-Spine-r022.md) | Selective reference for a decision. Follow a question to its case and the numbered lines in the book. |
| [TRACE v0.6.0](TRACE-v0.6.md) | The full argument, assumptions, mathematical companion, foundations and the historical v0.5 reading. |

Keep all three filenames together for offline reading. The specification governs the claims. If a short reading leaves out something that could change the next act, open the source section or leave the question unresolved. The r022 revision identifies both companions of this specification. The dated 0.6.8 reading and the r020 working copies keep their original names, pages and references.

**Try a change of aim.** [Asha wants to play the last beat](TRACE-Spine-r022.md#new-possibilities). Under either light she can make a sound. Another setup lets her choose between instruments under one light and costs her the entire turn under the other. Change what she asks for. Then check whether a display counting only open panels could reveal the trade. [Open the full comparison](TRACE-v0.6.md#new-possibilities).

## What can change the decision?

| From the Core | When to look further | Check in the specification |
| --- | --- | --- |
| Honour a refusal. | A clear no ends that offer. The agreed correction can still be due. | [What survives the refusal?](TRACE-v0.6.md#after-a-no) |
| Work back from the effect deadline. | [The studio](TRACE-Spine-r022.md#b15) closes at 15:30. A yes at 15:22 can fit. A yes at 15:23 leaves too little time. | [Check the last arrival and the resources](TRACE-v0.6.md#book-5-clocks-correction-and-construction) |
| Check the premises. | [The bow](TRACE-Spine-r022.md#agreed-route) must reach the player. The clock alone cannot tell us whether either shop has one. | [Change the stock assumption](TRACE-v0.6.md#agreed-route) |
| Check what arrived. | [A conditional answer](TRACE-Spine-r022.md#forecast-replay) counts as a reply. The condition still governs. | [Reply and booking](TRACE-v0.6.md#forecast-replay) |

The [Core in the specification](TRACE-v0.6.md#core) supplies the wording of both short openings. Section numbers in the Spine lead back to the governing text. [Test whether someone can use a correction](TRACE-v0.6.md#found-8-one-edition-complete-and-spine-reading-profiles).

## Changes since v0.5.0

- Start with a possibility worth making together. Work out who can try it, learn from it, change course or refuse. A refused offer can leave a correction owed.
- Follow a plan across people who see different things at different times. A schedule that fits on paper can require a decision no participant can make with the information they hold.
- Separate an instruction already given from an invitation that still needs an answer. A needless question can close the last window for doing what someone asked.
- Check what the next holder reads and what the person receives. An offer written, a job completed and a useful result delivered can come apart.
- [Can holding tomorrow cost someone today?](TRACE-v0.6.md#a-bench-today) Compare the choices each person has in the same situation before summarising gains and losses.
- Carry costs, unfinished work and control of saved time into the next round. Look for who gains room and who has to absorb the load.

The mathematical companion and foundations give bounded models and ways to challenge them. The [earlier r020 guide](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/R020.md) links to the Core, AI Spine, working readings and reproducible examples. The working series uses its own numbering.

## Check a correction

[Follow the printer’s permission and Mina’s receipt](TRACE-v0.6.md#checked-inputs). The [offline comparison](examples/arrival_v060.py) checks the extra transfer and the original decisions. Run `python3 -B examples/arrival_v060.py` with assertions enabled. The new cases feed imported values into steps that previously assumed checked facts. An independent clean log can keep a first attempt available even when a negative field is repeated. The example still sends requested news after the booking window closes. A verified refusal settles the scarf decision. A stale ticket needs a current check. A repeated receipt leaves one known request in place. At expiry check use or expiry. The r020 source remains available at its original revision.

## When checking changes the answer

[Can both desks keep Noor’s promise?](TRACE-v0.6.md#check-order) Lifting one handset can erase or create the signal the other desk needs. Fix the checks first and include uncontrolled orders among the possible histories. A message about the current state can arrive in time and still miss the state at the moment of observation. The two-desk example checks the types of its controls and rejects a third actor. [Run the local example](examples/check_order_v060.py) with `python3 -B examples/check_order_v060.py`. It compares the component test with all local rules for each panel and tests a shared line that the check can block.

## Verify the files

The [checksum list](SHA256SUMS-v0.6.0.txt) covers the three readings, this note, both runnable examples, the source record and the offline verifier. With Git line endings preserved, run from the root using Python 3.11 or later.

~~~sh
sha256sum -c SHA256SUMS-v0.6.0.txt
python3 -IB checks/verify_v060.py --candidate-only
python3 -IB examples/arrival_v060.py
python3 -IB examples/check_order_v060.py
~~~

The first Python command checks the portable set. It checks the short readings against the source, recomputes the studio deadline and checks the wording offered to Sima. Use the raw Markdown if a viewer drops a symbol, a factor or a subscript. Some MathML converters retain the old v0.5 timing expression as plain text. The [copy check](TRACE-v0.6.md#travelling-copy) gives its meaning. The complete book ends with “End of complete v0.5.0 research specification.”

The two examples above are included. Older programmes linked in the readings are separate, versioned examples. Only the checks and two example commands above are intended to run in this standalone folder. In the complete TRACE repository, omit `--candidate-only` to verify the earlier standalone files as well. The verifier uses no network. External links to prior editions and research are optional. Find the publication status in the [release register](https://github.com/markgoodbody-bit/TRACE/releases).

## Evidence and scope

Practical efficacy remains **UNVALIDATED**. The finite examples test particular relations under stated assumptions. They leave open whether a reader makes a better decision and at what cost. Optional interfaces remain proposals. The specification supplies no full-language implementation, independent permission to act or rule for ranking people. A specific counterexample, simpler route or account of a changed decision is welcome on [TRACE #52](https://github.com/markgoodbody-bit/TRACE/issues/52).

The UTF-8 text `TRACE-v0.6.md` contains 402,926 bytes. Its SHA-256 is `8a9134aed6add06c1bc687bb4da089986dff3f13b698233498ff061e245b0bad`. The standalone v0.3, v0.4 and v0.5 files retain their bytes and paths. Four v0.5 JSON examples keep their earlier identifiers. The [existing training permission](https://github.com/markgoodbody-bit/TRACE/blob/4926b618ecd7a648bdf01cece5a843e625864b31/AI_TRAINING_PERMISSION.md) retains its original scope. No additional training or reuse rights are granted here.
