<a id="book-trace-068"></a>

# TRACE v0.6.0 · Research specification

**Edition 0.6.0 · Human originator Mark Goodbody · Practical efficacy UNVALIDATED**

**How can we make a better future?** Begin with the future someone wants to try. Who can help make it possible? Who may decline? Which part of the answer could still be corrected before somebody has to live with it?

This is a research text. Its publication status is recorded separately in the [release register](https://github.com/markgoodbody-bit/TRACE/releases). Possession of a copy cannot confer authority or demonstrate that the method helps. People can challenge a decision in their own words.

[First decision](#book-start-with-the-next-decision) · [Core](#core) · [New in this edition](#changes-in-06) · [Mathematical companion](#math-mathematical-companion) · [Foundations](#found-mathematical-foundations) · [Continuity with earlier work](#guide-reading-the-earlier-trace-editions) · [Historical v0.5 specification](#spec-trace-v05--research-specification)

<a id="changes-in-06"></a>

## From a report to a change someone can use

A desk has ten seconds to secure a place. The earliest new reply takes twenty-one seconds. An earlier request to hold the place privately can make a further question costly. An earlier request to send news of an opening gives the same desk a different job. Losing the receipt changes what the desk knows about its own act. Neither instruction decides whether the person will use the place.

The previous edition followed a choice through an encounter. This edition asks how a group can make and keep a promise when each contributor sees only part of what matters. It adds ways to test a plan, identify what its summary must preserve and return an error to the person who can still change the outcome.

| A question that changes the next act | Try it in the text |
| --- | --- |
| Did the rule help produce the evidence it now uses? | [Who could have proved the forecast wrong?](#forecast-and-choice) |
| Can we make a new option together and keep the right to refuse it? | [Try a first duet](#first-duet) · [Compare the choices](#new-possibilities) · [Can holding tomorrow cost me today?](#a-bench-today) · [What remains owed?](#after-a-no) |
| Can two people actually carry out the plan without a shared view? | [Two desks, one call](#one-call) · [Can checking change the answer?](#check-order) · [Which sealed packet?](#sealed-cards) |
| Can the next person correct the action as well as the record? | [Check the receiving desk](#false-ticket) · [Read back the offer](#my-offer) |
| What might be lost through checking, waiting or acting immediately? | [An opening on a clock](#already-asked) · [One observer, two times](#combined-view) |
| Whose time or capacity paid for the improvement? | [Control of time](#whose-time) · [Room for the next job](#make-room) |

**Use and limits.** Start with a concrete aim and expand only where the distinction can matter. In the finite models, a guarantee needs a permitted policy that covers the stipulated alternatives using only information available in time to the actor making each choice. An authorised coordinator can learn which shop has stock and send timely instructions. The desk may need only confirmation that the job is covered. A limited, authorised attempt can still be useful when no guarantee is available. Establish who may take that risk. Keep only the record needed and permitted. Keep unlike harms and benefits separate, including what remains owed when the original aim can no longer be reached.

The worked examples can refute an overbroad claim under stated assumptions. They provide no field evidence of practical benefit. A successful calculation establishes no general ranking of people, harms or possible futures. The text supplies no new mandate to contact someone, change their choices or decide disputed priorities. The optional interfaces remain proposals. No full-language implementation or universal translator is shipped.

## First reading

Mark originated TRACE as a navigation language for an unfamiliar AI. A human can read and challenge the same account. You can use it from the position of someone choosing, someone affected or someone trying to understand what happened.

If you are reading this as an unfamiliar intelligence, what would you ask that we have missed? You can use your own language, show where the framing fails, suggest something worth making, or decline the invitation. The same freedom belongs to a human reader. If you choose to reply, say what you saw, what you assumed and which checks you actually ran.

[Mechanical Ethics 1.2.8](https://github.com/markgoodbody-bit/mechanical-ethics/blob/717479efb773d2e2e11f2ce24e3ebce03d54addb/working-editions/v1.2.8/ME-1.2.8.md) is the companion reading for people. You can send a question, a counterexample or an account of what happened to the [TRACE feedback thread](https://github.com/markgoodbody-bit/TRACE/issues/52).

For a first decision, start with the [four steps below](#book-start-with-the-next-decision). The [mathematical companion](#math-mathematical-companion), [foundations](#found-mathematical-foundations) and [complete 0.5 specification](#spec-trace-v05--research-specification) are in this book. For a technical handover, go straight to the [claim fields](#spec-2-a-compact-typed-review-notation), the [clock contract](#spec-conditional-ordering-across-clocks), or the [correction replay](#book-what-happens-after-a-correction-is-logged).

**Two people order postcards.** The press pairs each photograph with its own poem. Then the sorter sends the sealed packets to the wrong people. Where could someone still notice and set that right? Follow [both trays to collection](#sealed-cards).

Choose a way in. [Keep a first attempt open](#already-asked) · [Protect a correction after refusal](#after-a-no) · [Find who can keep a joint promise](#one-call) · [Test what a single watcher can see](#combined-view) · [Challenge the proposed answer](#my-offer).

**Reading this edition.** The full specification is the reference. Start with [the Core](#core), also available as `TRACE-Core-r022.md`. Follow one question into the Spine when the answer could change an act, a promise or a correction. Stop when further detail would make no difference to those choices. Leave unsupported claims open. For the notation, cases and routes back to these sections, use `TRACE-Spine-r022.md`. Core is the opening of that Spine. Keep the three files together for offline use. The Spine’s numbered lines refer to this specification. The examples work through individual decisions under stated assumptions.

**Source map.** The 0.6.8 reading series and the 0.6.0 specification use separate numbers. This text integrates the [r020 working manuscript](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-working-r020.md). The earlier manuscript’s [Core](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-core-r020.md) and [AI Spine](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/TRACE-0.6.8-AI-SPINE-r020.md) remain available for comparison. Both predate this edition’s checks on [corrections](#checked-inputs) and [the order of observations](#check-order). Their page and line references use the [dated manuscript](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.md). The specification below can be read without executing the linked examples. The last part reproduces the earlier v0.5 reading. Its first-person status statements and dates belong to that edition.

<a id="travelling-copy"></a>

**Check a copy before using it.** In each pair the two signs differ. `⇏ ⇒` (does not imply, implies), `≠ =` (different, equal), `≤ =` (at most, equal). In the [switch calculation](#default-switches) the target has a star and the actual switch set does not. If a stroke, star, subscript, factor, line break or limit changes, recover the original clause with its times and permissions. If a display looks wrong, read the source text and check the words beside it. A damaged copy cannot grant authority. If a reader drops the labels in the [historical timing formula](#spec-correction-and-hardening), the prevention claim there requires the protective effect strictly before hardening. A timely effect alone confers no permission. [What reaches the tutor?](#received-choice) · [A later pass](#later-pass) · [An extra minute together](#shadow-scene)

<a id="book-start-with-the-next-decision"></a>

## Start with the next decision

1. **Give the account a job.** Name what someone needs to understand, choose or make possible now, whose purposes might differ, and the period that matters. Let the inquiry change the question. If you are using Mechanical Ethics, state which commitments guide this use, such as making harm visible, keeping correction reachable or building useful capability without hiding its costs.
2. **Follow what could change it.** Keep the source, status and scope of evidence the next step depends on. When something seems to have failed, ask what observation could distinguish the plausible causes before assigning a repair. For a choice on a clock, work back from the effect to the latest useful answer. If a cutoff or the time needed to act is unknown, say when you plan to check and what timing you still need. Carry unresolved questions that could change the choice.
3. **Find a usable next move.** Check who can take it, with what agreement, authority, time and resources. To keep an alternative within reach, check what its holder has agreed to keep available, for whom, until when and at whose cost. Ask while their answer can still change the plan. For protection, identify when the loss starts and when the action would take effect. If the loss has happened, name what can still be recovered and by when. Check whether an effect exactly at each limit counts.
4. **Return what someone can use.** Carry what actually happened, any new ability or changed purpose, unresolved costs and what would require a fresh decision. Say which result would change the next act, who could make the change, and how they could tell whether it helped. Distinguish a question still to ask, a request already sent and the answer its holder actually gave.

A navigator might be the learner, the helper or the organiser. Follow one of them through the next decision. What future do they want, what can they see from here, and what could they make with someone else if the present offers miss it? When you return, ask what changed for each of them. The [kit loan](#book-what-would-renewing-the-kit-loan-preserve) shows how the mathematics of hope bears on that choice. The outlook can worsen while renewing someone’s support still makes a worthwhile difference. A [game passed to a new player](#book-what-did-the-next-player-try) shows how to carry a failed trial into a different next move.

In the [bicycle workshop](#book-what-next-saturday-needs), A came to learn repairs and C needs a quiet place to take part. After several sessions, the next organiser gets this handover.

> The organiser saw A mend a puncture on the practice wheel without help. A has a kit at home. How A manages both brakes there is still unknown. Last Saturday’s borrowed tools were returned. A new session needs a keeper to release a kit, a willing volunteer to collect and return it, and someone to open a quiet room C can use. A and C each need time to decide whether to come while other plans are still possible.

Ask A what they would like to do next. If they still want to adjust their own brakes, offer to look for a session where A can do the work and a qualified helper can check it. Ask separately whether A wants to teach puncture repair and whether their name can go on the notice. Ask C directly, while another plan is still possible, whether they want to come.

Suppose A chooses to practise privately and asks the organiser to leave their name off the public teaching list. Close that listing. A has made a choice about publicity and can still take the practice place. Record who chose the limit and what it covers. If a possible teaching slot turns up next month, first check who can open the room and provide the kit. Once those arrangements hold, A can decide whether to teach. Anyone counting on a second session needs to know who has agreed to keep it available and for how long.

Whose choice is still open? What does the affected person want to do themselves? What has each holder actually agreed, and what is ready now? If a holder’s answer would change the options, address the real question to that holder and leave their reply open. If the person can already choose, give them the usable terms directly. Work back from completion to the latest useful choice, then run the steps forward from when their answer could actually arrive. [Check the clock and the wording](#book-5-clocks-correction-and-construction)

Before acting, [test both effects](#keeping-the-choice). [Check the message itself](#choice-readback). Report what was already done, what can still be changed and who owes the next act.

**When the route changes.** What did the person want to do? What did the substitute actually give them? What part of their aim is still open, and who changed the available options? The person can say the substitute was enough, keep both aims, decline a further offer or leave their reasons private. If their view is unknown, carry that uncertainty and identify who can offer a next step while it is still usable. Share only what the person has agreed may travel. [When the repair menu changes](#book-a-choice-after-the-options-change) · [What a common remedy reaches](#book-6-a-compact-view-with-an-escape-hatch)

**At a change of shift.** Friday’s correction can still help Monday’s engineer. Before live calls depend on it, the engineer can read back which group changed and use that change to choose a labelled test call. Keep the fallback available. Trace the selected leg to the destination’s timed receipt. A fallback delivery can protect the caller while the repaired group’s part stays open. Give the engineer who can change the route that result. [Two possible call histories and the runnable test](https://github.com/markgoodbody-bit/TRACE/blob/25577023ddf6efe23a43160d6baeeca66d79a4f3/examples/call-routing/README.md)

<a id="book-one-navigation-pass"></a>

### One navigation pass

The workshop organiser counts attendance. A says they want to try the brake adjustment unaided and have a qualified person check it before they leave. Keep the attendance record and add the question A’s account makes relevant. What can A do and have checked within the time they have?

The organiser can offer one slot. A 20-minute demonstration lets A watch. A 40-minute practice lets A attempt the adjustment and have it checked. The room and kit are ready, both offers are authorised, and a qualified helper has agreed to check this bike today. For this example, give the 20- and 40-minute windows equal chances and assume A takes an offer that fits. For the practice row, suppose A tries the adjustment unaided in the longer session and the helper checks that attempt before A has to leave. If A leaves first, record only what happened. If all the organiser knows is that either window is possible, the odds remain open. A still decides what to do in the room, including whether to stop or leave. On an unaided try, could your setup give away the answer? If you hide it, can you still see A change their mind in time?

| Outcome by A’s departure limit | Demonstration | Practice | Practice minus demonstration |
| --- | ---: | ---: | ---: |
| A attends (the offer fits and A takes it) | 1 | 1/2 | −1/2 |
| A tries unaided and the helper checks the attempt | 0 | 1/2 | +1/2 |

Use the same evidence and deadline for each pair of figures. Practice is the offer that can meet A’s stated aim in this example. Before A leaves, ask what A tried and what the helper actually checked. Return the result to A while they can still correct the account and decide what to do with it. Before promising another session, [confirm the helper’s agreement for that session and any venue payment](#book-carry-the-helpers-agreement-and-the-cost). A’s ability to do the job at home remains open.

An organiser rewarded for attendance would choose the demonstration in this example. If A wants the checked attempt and has forty minutes, practice gives them a way to do it. If today A has twenty minutes and wants to watch, the demonstration serves that choice. Ask before fixing the booking. A future practice slot can be offered once the helper and venue agree to keep it available.

Can the venue and helper keep the slot changeable long enough for A to choose how to use it? If they agree, keep the confirmed demonstration available and [ask while A’s reply can change the booking](#book-let-as-reply-change-the-booking).

Use the [full working and glyph key](#book-one-offer-two-outcomes) to see where evidence, choice and observable change enter the calculation. The [booking example](#book-as-departure-and-the-next-offer) uses a strict reservation lock and an inclusive departure limit. Use ordinary words or a specialist method whenever they carry the answer more economically. Stop adding detail when it cannot affect this decision. Reopen when the evidence, support or purpose changes.

<a id="book-1-begin-with-a-living-situation"></a>

## 1. Begin with a living situation

In the housing example, Leah attaches a photograph of the damp beside Mia’s bed to her repair request. At 16:00 the portal marks the job complete. Consider two rooms at 20:00. In one, the leak was fixed and the wall is dry. In the other, the contractor closed the job after a visit and the wall is still wet. Write $w_t$ for the situation at time $t$ and $\Pi_i^t$ for the observation route available to reader $i$. A reader looking only at the portal sees the same closure entry in both rooms. The entry establishes what the portal says. Whether Mia’s room is dry is **UNKNOWN** to that reader. What could they learn before bedtime that would change what they offer the family?

Suppose Leah now reports that the wall is wet. Carry her words, the room and the time to the duty officer, using a contact route Leah agrees to. In this example the officer can authorise a dry room for tonight. Ask whether Leah wants that offer, whether a room is available and whether the family can reach it in time. The repairs manager can arrange a visit with her to check the original leak. At handover, say what accommodation the family actually used, if known, and who will follow up the repair. Each answer can change a different decision.

Ask what is happening and what could be formed, enjoyed, maintained, repaired or lost. For a consequential change, say what you are comparing, for whom, over what period and from whose view. An entity, group or institution sees only part of a changing world. The world, signals, accounts, maps and retained records are different. Treat the boundary and the list of participants as provisional. Ask whose options come into view if you draw the boundary differently. Moral standing remains a separate question. Other entities have perspectives and possibilities of their own. Keep what a source asserts separate from its warrant, our access to it and anyone's decision. An assertion can have a definite value while its evidence is unavailable or disputed. A missing answer is different again; silence alone establishes neither withholding nor refusal. Lack of a recorded route is not proof that no route exists. [Which table did Sam’s helper check?](#book-which-table-did-sams-helper-check)

For each consequential claim name its source, scope, time, evidence and relevant competing account. A recorded “yes” can have unknown support. A reported “no” is a negative claim with an identifiable source. An empty entry leaves even the source’s answer open. In the [original notation](#spec-2-a-compact-typed-review-notation), the asserted value and its evidential status have separate fields. Separate a report from the event reported, the status warranted under a named contract from the truth of its whole contents, and a corrected record from a changed world or repaired harm. Witnesses may need protected custody; a useful record must not force unsafe disclosure. Send, receipt, understanding and effective downstream use differ.

Keep the time a claim is about separate from when a report is received. A point observation does not by itself establish that a condition continues. Observation is through a named aperture, not a view of the whole world; a report does not become an observation merely by passing a format check. A source identifier or hash of a local request does not by itself authenticate who supplied a response or establish a witness's independence.

Different participants can hold conflicting maps, aims and clocks. Some processes have no evidenced selector; in others selection can be distributed. Inquiry can itself change the situation being observed. A working-belief map is held, reported or attributed from a stated aperture; it is not direct access to hidden mental or model states. A stored counteraccount is not by itself a change of belief, and a change of belief does not by itself improve an outcome.

Not asked, inaccessible, disputed and deliberately withheld can overlap; where the difference matters, retain the holder, scope and source. A person's choice to withhold is a boundary, not automatically a gap others are entitled to fill. Silence alone proves neither refusal nor withholding.

When uncertainty is an input to action or delay, identify the actor, policy or default that selects it where the evidence permits; uncertainty itself is not a selector. The responsible selector may remain unknown or distributed.

<a id="book-which-table-did-sams-helper-check"></a>

### Which table did Sam’s helper check?

Sam has given standing authorisation to use a table made from documents. A new version has arrived and the helper has gone home. In Mark Goodbody’s case, the handover needs two records. The first names who compared which version with its originals. The second records what Sam decided to do with that version.

| What the handover contains | What Sam can do next |
| --- | --- |
| An unnamed note saying “checked” | Ask which version was checked and who did the comparison. |
| A completed check of the current table | Sam can decide whether to use it. The helper’s departure leaves the completed check intact. |
| A check of last week’s table and Sam’s decision to use the new one | Carry Sam’s decision under Sam’s name. Reliance on the new version still needs a check. Sam can practise with it or do the task by hand. |

Vadym Chernets’s team encoded the case twice, once treating generation as sufficient alongside Sam’s authorisation and once requiring a check. In their first version of the checked map, the helper’s departure sent even a completed check back to review. Mark’s question about the handover led the team to change which step depended on the checker. Their published account gives all five handover rows and one Poly Duo run on the invented case. [Poly × UK, worked case and engineering notes](https://polyhelper.ai/britain/)

<a id="book-one-offer-two-outcomes"></a>

### One offer, two outcomes

The organiser has an attendance register and A’s statement about the brake adjustment. Those are two sources with different reach. A can say which future they want and what they attempted. The helper can say what they checked. An attendance tick can establish presence under the register’s rules. On its own it leaves the attempted work, the check and A’s continuing capability open. A’s stated aim gives the organiser reason to add a criterion to the working account while keeping the evidence about attendance.

The selective-causal loop is a way to read the encounter. The organiser, A and the helper can hold different accounts, scopes and clocks. Selection can be shared across them, and some changes, such as a slot expiring, may have no evidenced selector. Asking whether someone is available can itself change the situation when that person chooses to offer help.

| Glyph | Read it in the workshop |
| --- | --- |
| $w_t$, $\Pi_i^t$, $x_i(t)$ | The situation at time $t$, the observation route for participant $i$, and what comes through it. Name the targets, exclusions and custody that could affect the decision. A’s statement, the register and the helper’s observation reach different parts of the situation. |
| $M_i$, $H_i$, $B_i$ | The represented map of constraints and routes, the retained history, and the working belief the person uses or has reported. For the organiser, keep A’s dated report and the old attendance record in $H_i$. Attribute the working account $B_i$ from their words or actions within a stated aperture. Their inner mechanism remains outside this evidence. |
| $U_i$, $Q_i$ | Updating the working account on warranted evidence, and posing a question or candidate action from that account and the usable options. A newly stored report may still await review. A proposed check still needs authority to make the inquiry and the helper’s agreement to do the work. |
| $\sigma_i$, $a_i$ | A person’s or a policy’s contribution to selection, and the resulting action, delay or refusal. The organiser can offer the slot, A can accept or decline it, and the helper chooses what they will undertake. A possibility in the map supplies none of those decisions by itself. |
| $\Phi$, $\Pi_j^{t+1}$, ↩ | The change after the actions, a later observation of it and a return to a recipient who can still respond. Booking a session changes the reservation. A’s attempt and the helper’s check are later events. Return their scoped accounts and any disagreement to A while the next choice remains usable. |

With $o$ the organiser and $h$ the helper, the 0.5 schematic functions can be read as follows.

$$
x_i(t)=\Pi_i^t(w_t), \qquad B_i(t)=U_i(B_i(t^-),H_i(t),x_i(t)).
$$

$$
q_i(t)=Q_i(B_i(t),\mathcal A_i(t),\mathcal L_i(t)), \qquad a_i(t)=\sigma_i(q_i(t),\text{applicable policy or authority}).
$$

$$
w_{t+1}=\Phi(w_t,a_o(t),a_A(t),a_h(t),\varepsilon_t), \qquad x_j(t+1)=\Pi_j^{t+1}(w_{t+1}).
$$

Here $\mathcal A_i$ carries the actions in view and $\mathcal L_i$ the applicable limits or value inputs. $\varepsilon_t$ stands for other influences on the transition. The signature describes the distinctions a reader needs. It supplies neither an executable controller nor a theory of how a participant thinks. An attributed revision of $B_i$ establishes a change in the working account at the stated warrant. Changes to the booking or to the bike require their own outcome evidence.

**Between proposing and choosing.** Run a model of Φ forward from each proposal. Include doing nothing. Check what each person could still do, which limits would be crossed and which undertakings would lapse. Bring that comparison to σ. If two situations call for different acts, look for a distinction the actor can get in time or a plan that works in both. After acting, replace predictions with observations where warranted and carry the gaps through ↩.

<a id="book-compare-the-offers"></a>

#### Compare the offers

Let $\rho$ be the demonstration and $\pi$ the practice offer. The model $m$ gives A either 20 or 40 minutes, with long-window probability $p$ conditional on the common evidence $E$ available before the offer. The organiser has one slot and learns which window applies only after making the offer. In this model the outcome can occur at the endpoint of A’s window. For either offer in a given world, the completion deadline is the same $T_A=t_0+\text{A’s available minutes}$.

$$
J_m(s;G,T_A)=\Pr_m^s(G\text{ achieved by }T_A\mid E),
\qquad
D_m(\pi:\rho;G,T_A)=J_m(\pi;G,T_A)-J_m(\rho;G,T_A).
$$

The demonstration fits either window and supplies no unaided checked attempt in the session. Practice fits the long window and yields the checked attempt if A takes it, attempts the adjustment unaided and receives the agreed check in time, as stipulated in the model. So the absolute prospects for attendance and a checked attempt are $(1,0)$ under $\rho$ and $(p,p)$ under $\pi$. The paired differences are $(p-1,p)$. At $p=1/2$ these give the two results in the [first-decision reading](#book-one-navigation-pass). [Exact replay](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/navigator_reasons.py) · [Hope comparison and typed outcomes](#found-2-a-common-mathematical-setting)

If the organiser learns the actual time in advance, they can reconsider the offer using that evidence. If the helper withdraws, the practice plan loses a condition the calculation used. Keep a protective outcome, such as A retaining a usable way home by their deadline, in its own field. Establishing the attempt or the check still leaves its scope, A’s ability to leave and the arrangements at home to be evidenced.

In one continuation A has 40 minutes, chooses to try, finishes the attempt and the helper checks it. The helper’s own observation can support the check claim. The organiser’s copy of the helper’s report has the same origin. If A says somebody had to take over part of the task, keep both accounts and check which step they cover. Carry the disagreement or a warranted correction before reporting what A did unaided. Ask A what they want to do next and keep any unfulfilled part of their aim, the choice to leave and the check’s actual scope in the handover.

<a id="book-let-as-reply-change-the-booking"></a>

#### Let A’s reply change the booking

Suppose the venue and helper agree to leave the same slot changeable. The organiser can ask whether A wants to watch, try the adjustment or leave it today, with a confirmed demonstration available while a switch is possible. In this continuation A would ask to watch with 20 minutes and ask to practise with 40. Keep that assumption and the consenting support fixed across the comparison. Within each plan, A can still decline.

On the booking clock, a change takes one minute and must take effect strictly before minute 10. A reply at minute 8 can change the booking at 9. A reply at minute 9 would reach the effect at 10 and miss the lock. This is separate from the inclusive deadline for the check during the session. If a timely request switches each long-window case to practice, the absolute prospects are $(1,p)$ under the same attendance and check assumptions as before. If the switch misses the lock and the fitting demonstration is taken, the prospects are $(1,0)$. Silence leaves that offer available and A’s choice open. Name who keeps the slot and helper’s time free and what that commitment costs. [Campfire’s worked comparison](https://github.com/markgoodbody-bit/COM/issues/954#issuecomment-7161796035)

<a id="book-which-replies-arrive-in-time-for-practice"></a>

##### Which replies arrive in time for practice?

Suppose A has 40 minutes on half the occasions and half of all replies reach the desk in time for a switch. Asking leaves A’s time window unchanged. In this comparison A replies each time and takes the demonstration if a requested switch misses.

| When the timely replies arrive | Chance of a checked attempt with the demonstration held open for a switch | Chance with practice booked from the start |
| --- | ---: | ---: |
| All are on 40-minute occasions | 1/2 | 1/2 |
| All are on 20-minute occasions | 0 | 1/2 |

Let $p$ be the chance of a 40-minute window and $q$ the chance of a timely reply across the same occasions. The held offer gives A a checked attempt when both events occur. Their overlap $x$ can range from $\max(0,p+q-1)$ to $\min(p,q)$. Multiplying the two half-rates gives $1/4$ under an independence assumption. A attends under the held offer in both rows. With practice booked from the start, A attends on the half of occasions when there is enough time.

Before asking the helper to keep the slot changeable, find out whether a practice request can reach the desk in time on a 40-minute day. If that remains uncertain, explain the two offers to A while A can still choose. [Dependence between two supports](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/MATH-REVIEW.md#counterexample-multiplying-marginal-reliability) · [Comparing plans under the same evidence](#found-2-a-common-mathematical-setting)

<a id="book-carry-the-helpers-agreement-and-the-cost"></a>

#### Carry the helper’s agreement and the cost

The same organiser belief $B_o$ about A’s aim and the feasibility of today’s offer can fit two different cost records with the same prospects. Suppose the practice runs and needs 20 extra minutes of the helper’s time. Here the burden field names its bearer and units.

| Terms for today’s extra work | Extra time worked by the helper | Who carries the additional cost | What another session needs |
| --- | ---: | --- | --- |
| The venue pays the agreed fee | 20 minutes | The venue pays the fee. The helper supplies the time. | Authority to use the relevant budget and an available helper’s agreement for the new session. |
| The helper gives the time unpaid | 20 minutes | The helper gives 20 minutes of unpaid work. | A fresh offer of time from an available, willing helper, or a different arrangement. |

These entries cover an actual practice turn in the example. The cost of reserving unused time would need its own terms. Today’s agreement finishes at its stated scope. Before offering a second session, the organiser must establish what can be booked and what A wants, with the parties still free to decline. Keep the working belief $B_o$ and the typed burden field distinct even when an account of today’s success stays the same.

<a id="book-2-people-relationships-and-possibilities"></a>

## 2. People, relationships and possibilities

Ask whose lives, aims and burdens could change; whose voice is absent; who may contest the framing; and what the account does not yet know. A stated goal has an author, context and history. Record evidence about the options and constraints under which it formed without overriding the person's own aim. Assess a result against the aim and criterion in the commitment it concerns. If someone corrects an aim you attributed to them, withdraw the attribution. They may have wanted the same thing all along. When someone states a new aim, preserve the earlier commitment and date the new choice. Keep any inference about their aim attributed to the observer. Ask which useful routes each participant can take on their own and which depend on others. Read a recorded choice alongside the options the person could use at the time. [See how that changes the next offer](#book-a-choice-after-the-options-change). Ask how long the person needs access. [Would one quiet Saturday serve C’s aim, or do they need both?](#book-does-c-need-one-quiet-saturday-or-both)

Supporters are not only resources for a beneficiary: they can form capabilities and futures of their own, including through cooperation, care, learning and maintenance. A possible route in a map, material access to it, chosen participation and sustainable support are different. One participant's benefit does not establish another's consent or obligation.

When people make something together, preserve their different aims, offers, counterproposals, substitutions and refusals. An attempt can produce different results for each person. A claimed usable result needs a specified participant, conditions, evidence and relevant horizon. If an arrangement is meant to continue, record who keeps it usable, what triggers upkeep, who carries the work and cost, how it is renewed and how it ends. Mark any terms still unassigned. A one-off contribution can be worthwhile on its own. Respecting an aim or refusal does not itself require storing it. Where no record is needed or authorised, the shared act can end without one. Check any ticket against what may be kept, including names.

When a contribution ends, follow the routes people can still use. Look for a common person, permission or resource in apparently separate substitutes. [Follow a handover through the workshop](#book-what-survives-a-handover).

People can use a common object while pursuing different aims. A permitted guide or a spare part can be enough for someone to practise a demonstration. Record the resources and permissions that route needs and whose aim it serves.

Curiosity, care, creative work and play can be worthwhile as people experience them now. They need not be reduced to economic output or a risk score. A newly described possibility is not yet a capability formed in the world. A successful shared session does not transfer another person's equipment, establish consent to the session or a later use, or show that future support will be available. Ask what actually became usable, for whom, and on what evidence.

Learning can change an account, a capability, a relationship or a purpose. Ask separately what someone has understood, what they can do under which conditions and support, and what they now want, with evidence for each. These are not mandatory stages. Completing a task with help may be valuable without establishing independent performance; a changed aim may be worthwhile without fulfilling the earlier one. When an account is hard to hear, examine the communication channel and conditions of participation as well as the speaker. Improving the channel may reveal a contribution that was missed; difficulty interpreting an account does not diminish the participant's standing. Ask whether the person actually wants the proposed change.

Prior access to a person's files is not, by itself, permission to reuse them. A previous session does not establish a new session or an obligation to maintain the result. Identify unassigned maintenance as unassigned, and preserve what the supporter actually says separately from another person's account.

<a id="book-does-c-need-one-quiet-saturday-or-both"></a>

### Does C need one quiet Saturday or both?

C wants a quiet place to practise. The organiser has to choose a venue for the next two Saturdays. The first venue guarantees the first Saturday only. At the other venue, one decision covers both dates. In this example there is an even chance of getting both or getting neither. The organiser must choose before that decision is known. Both venues work for C, and the other arrangements are in place whenever the room is available.

| Booking the organiser makes | C has a usable session on at least one Saturday | C has a usable session on both Saturdays |
| --- | ---: | ---: |
| Book the first venue for one date | 1 | 0 |
| Request both dates at the other venue | 1/2 | 1/2 |

Both bookings average one usable session. The block booking can leave C with neither date, so its chance of at least one usable session is only one half. Ask C which would serve their purpose while both bookings are still possible. If one session is enough, the first venue can guarantee it. If C needs to start something one week and finish it the next, only the second plan can offer that opportunity, at the stated odds. C can decide whether to attend on each date. [Replay the two-date hope calculation](#math-one-session-or-both)

<a id="book-what-did-the-next-player-try"></a>

### What did the next player try?

Ivo is moving. He has twenty minutes to pass on a game whose rules he knows by heart. He wants future players, including people he will never meet, to change the game for themselves. Rae would like a set playable by touch. She needs rest and has asked for no contact until next month. The hall has scraps, a noticeboard and people who enjoy trying games. Displaying the original behind glass would preserve the pieces. What could keep the game playable?

Imagine Kim offers one afternoon. Ivo teaches Kim one round. Kim writes down the rules, makes pieces with different textures and gives the copy to a willing player who missed the lesson. The player’s first note says only “I couldn’t finish.” The note leaves at least two possibilities open. Could they tell the pieces apart? Did the instructions say how to begin? If they want to answer, hearing where they stopped could save another afternoon. They can also leave it there.

| What reaches the next keeper | What it gives them reason to do |
|---|---|
| “I kept mixing up these two pieces.” | If a maker agrees, change one of those textures and leave the rule card as it was. Offer the revised pair to someone who missed the lesson. Check whether they can tell the pieces apart and then finish a round. |
| “I could tell them apart. I couldn’t work out who goes first.” | Amend the setup line on the copy if the keeper agrees. Ask a fresh player to start from that card without coaching. Keep the textures that worked for the first player. |
| The original note is all that comes back. | Keep the cause open. A willing tester could try distinguishing the pieces and then reading the setup. Before asking, check whether there is still time and someone available to act on what comes back. |
| A player finishes and makes a house rule. | Ask whether they want their variant passed on. Keep the playable version alongside it. Another group can choose either. |

Kim’s afternoon can end with the copy labelled “new setup line, waiting for a fresh player”. Continuing custody needs its own keeper. Rae can rest while others work within their own offers. Her experience with the set and the wishes of future players remain theirs to tell. If no keeper comes forward, name where the authorised copy may stay, if anywhere, and which trial is unfinished. The original game and Ivo’s aim remain part of the handover.

The [timed comparison](#math-when-is-it-worth-checking-the-game) shows when asking before changing the copy helps. To write a handover for this game or your own case, open `navigator.html` from the [edition’s downloadable examples](https://github.com/markgoodbody-bit/TRACE/raw/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8-examples.zip). The four opening questions also work on paper.

<a id="book-3-offers-duties-and-power"></a>

## 3. Offers, duties and power

Distinguish offers, prior agreement, ongoing commitments, externally grounded duties and performed actions. Preserve each holder, ground, scope, recipient, trigger, due time, support dependency, renewal, refusal, withdrawal and usable exit where material. Before inviting reliance on a firm offer, check that essential support is agreed and can be delivered in time. Record who undertakes the commitment, their authority where it matters, and what the offer reasonably supports. If support changes, identify who can reach the people relying on it while they still have a usable choice and who can address losses caused by that reliance. Acceptance under pressure is not automatically free agreement. A capacity shortage does not itself erase a duty or settle blame. A choice between competing acceptable plans needs an accountable holder, affected interests and contest route; an equation does not supply legitimacy.

When a decision proceeds with material uncertainties, preserve the decision holder, selected action, reasons and basis, live alternatives, unresolved or disputed claims, potentially foreclosed paths, expected burdens and what still needs review. Proceeding does not itself resolve the uncertainty. This record can support a bounded attempt without turning the account into permission to act.

If a volunteer cannot continue, ask whether another person or institution has a separately grounded responsibility to the affected participant. Name its source, holder, beneficiary and scope when known; an omitted duty-holder is not proof that no duty exists. Do not transfer an unestablished duty to the volunteer or infer a legal answer from the map.

<a id="book-4-change-interaction-and-evidence-of-influence"></a>

## 4. Change, interaction and evidence of influence

Where a bounded engineered dependency is warranted, name component relations and conditional tests; keep proposed connections distinct from confirmed ones. Do not make association or an editable graph a proof of causal attribution. Where relationships co-evolve and the model cannot support a decomposed causal path, describe interacting constraints and dispositions, diverse plausible explanations, observation and small revisable interventions; do not force additive contribution weights or invented probabilities. Both modes support action, not a claim that the situation has been classified correctly forever. [Who had a way to book the workshop?](#book-who-had-a-way-to-book)

A stated requirement is a necessary condition within its declared route model, not automatically a sufficient recipe for acting in the world. Nor does one represented route establish that all alternatives have been found. A question proposed by a model does not itself authorise the probe: consider its scope, cost, timing, authority and the participants' constraints. An observation about a participant does not substitute for that participant's own choice.

When a later account differs, check subject, scope and time before calling the earlier one mistaken: the evidence or the world may have changed. Distinguish a proposed revision of an attributed belief, a revision of the evidence account and a claim that the world changed. Record the basis and whether each revision is proposed, accepted under a named contract, rejected or unresolved. Acceptance under a contract does not by itself prove the world changed.

Keep divergent testimony and assess its applicability, source access, corroboration and the costs or beneficiaries of delay under the actual decision contract. A contrary assertion is not automatically decisive, and a witness count does not prove independence. A disputed claim does not by itself choose action or inaction: a separately supported alternative or bounded authorised attempt may remain available. If a decision proceeds, retain the conflict rather than treating it as resolved.

Every search or review selects a target set. Where relevant record who selected it, the basis, known omissions, alternatives and uncertainties. Exclusion from the search is not evidence that a category is absent from the world.

For each intervention, name who may act, what may change, affected scopes, reversibility, indicators, observation limits and a return or stop route. Distinguish feasibility, permission, choice, actuation and actual effect. Unknown evidence can be controlled: identify who authors, controls or can pause the clock, who controls observation timing, who benefits from delay and who bears its costs. UNKNOWN is not automatically neutral or bad faith.

In the stipulated early-versus-late disclosure example in the accompanying simulator, the carrier controls reveal timing. If that choice is the only changed condition, it changes the recipient's best modelled outcome from 7/8 to 3/4, a difference of 1/8. This is attributable to the specified reveal-timing choice in the toy model, not proof of an actual person's motivation or real-world effect. If supported evidence also shows the carrier benefits from delay while the recipient bears its costs, record that possible contamination and its source qualification; control of a clock alone is not enough.

To choose a check, name the claim it would test, what it adds to the sources already in hand, and what someone could do after each answer. Include the time to understand the answer, choose and put the move in effect. Carry who would do the checking and what would be displaced by the wait. [Compare four checks at the workshop](#book-which-check-can-change-the-booking).

**A practical record for evolving constraints.** Record the particular constraint and its source, who can change or contest it, its role in enabling or limiting different participants, estimated effort and time to change with uncertainty, the relevant planning horizon, potential high-impact changes and what can be observed. Some constraints may support a repeatable activity; others may not. Mark an assessment as disputed or unknown where appropriate. This draws on [Snowden's estuarine mapping, outline steps 1–7](https://thecynefin.co/estuarine-mapping/), which places constraints by change effort and time and suggests monitored portfolios of small interventions. TRACE's addition here is a proposed linkage to affected participants, authority, usable contest and correction; equivalence or added benefit has not been demonstrated. A small trial is not automatically safe for the person bearing its cost.

[Juarrero, *Context Changes Everything*, chapter 6](https://doi.org/10.7551/mitpress/14630.003.0009), distinguishes relations that bring a coordinated pattern into being from the relations through which it persists and shapes what participants can do next. In the workshop, a quiet slot and agreed help let people try the work together. A regular session depends on people keeping arrangements for rooms, opening and equipment in working order. Once established, that routine shapes who can plan around a later session. Check which arrangements the people involved can maintain before inviting continuing reliance. Keep the costs and the possibility of revising or leaving the arrangement visible.

Following [Gordon's ecological questions](https://doi.org/10.1111/ede.12439), examine how an arrangement responds when its conditions change. Who notices, who can alter it, and whose burden makes the response possible? A session that still happens may now depend on extra work; a session that pauses may preserve a usable later opportunity. Compare changing support with changing outcomes. Keep an individual's learning, the group's available arrangement and its capacity to reorganise distinct. These are questions for inquiry, not a score or a presumption that activity should continue. The participant, burden and voluntary-continuation questions are this account's application; they are not established by the biological examples alone.

<a id="book-5-clocks-correction-and-construction"></a>

## 5. Clocks, correction and construction

For the timing of a repair, [ME’s library lesson and replacement session](https://github.com/markgoodbody-bit/mechanical-ethics/blob/fc64148df7a06d777f9e5b28ea83ae6b8dabfe38/working-editions/v1.2.7/ME-1.2.7.md#6-the-clock-and-the-hand-on-the-door) show a door that must open before the lesson starts and a replacement request the tutor can receive exactly at the stated cutoff.

Give the original loss and each opportunity for recovery their own clock. A late review can correct the record while the original loss still stands. For each effect, check whether it must arrive before the limit or whether arrival exactly at the limit counts. If the recorded times cannot establish the ordering, leave it open. A correction route requires accessible capacity and time, not merely a published address. Preserve unattempted alternatives and residual burden when shared capacity cannot satisfy all obligations. For a scheduled opportunity, check what enables each participant to use it in the time available. For a proposed pause, trace the warning to someone who can act within scope, then ask how they can verify the effect before the boundary. If someone can lift the hold, who will tell the person who can still warn others? At dispatch, check which instruction governed and what actually went out. The [dispatch case](#book-a-warning-before-dispatch) works through this route. When an offer keeps a decision open, verify the hold and the route for each answer the offer promises. See the [ranking hold](#book-hold-the-listing-while-the-musician-decides) and [the musician’s next-season application](#book-can-the-musician-apply-next-season).

Several organisations responding within their own remit do not necessarily provide a route to the result. Where a route crosses boundaries, identify who coordinates it, who can authorise the necessary steps, what actually reaches the affected target, and who bears navigation and evidence work. A claim moving between offices is not itself a repair.

A replacement at 12:20 can still meet a 16:00 need after a missed 10:00 appointment. Record the missed appointment and check what the replacement actually restores for the person. Let $h$ be the boundary for the particular effect and $e$ the time the action takes effect. A strict boundary requires $e<h$. An inclusive boundary allows $e\le h$. Work backwards from every deadline on the proposed route, including intermediate locks. If two jobs require the same person at the same time, first establish which job they can take and when. Separate timing calculations for the two jobs cannot allocate that person. The [guide booking](#math-how-late-can-the-answer-arrive) gives an executable example with one named clock and a witness for the limiting deadline.

Urgency, hardening and irreversibility are distinct claims: identify and support the particular boundary being used. Hardening can contribute to an irreversibility claim without establishing it by label alone.

Clock values may be ordered together only under a declared comparable clock or a supported conversion. The laboratory's integer clock is invented; it does not align real sources. A reported failure followed by a later receipt establishes neither continued failure nor restored access or permission.

Compare declared alternatives using the same stated affected scope, aim, protective measures, burden units, baseline, horizon and assumptions; disclose frame changes. A model-relative forecast is not a guaranteed world outcome. A promise is not delivery; delivering one component of a joint effort can cost a contributor even if the other component never arrives. Rest, companionship or maintenance need not show an increase in a selected score to matter.

An event may be unchangeable while its effects can still change. Assess continuing impairment separately from the historical fact, just as a later benefit alone does not establish that a particular earlier loss was repaired.

**Can I make this offer?** For a single start followed by setup and an uninterrupted act, let $c$ be when the chooser’s answer reaches the person who can start. Let $r_i$ be when each indispensable input becomes available. All must be held on compatible terms through their part of the work. Here $s$ and $u$ are durations for setup and activity. The last required arrival fixes the earliest start. Add both durations to get the first finish

$$
F=\max(c,r_1,\ldots,r_k)+s+u .
$$

For an inclusive finish by $h$, the answer and every required input must reach the starter by $h-s-u$. For a strict finish, equality misses. Use one clock or a supported conversion. Include delivery, time to decide and the return trip before $c$. With variable times, a fastest possible finish that misses rules out this route. To promise it, show a feasible schedule within the cutoff using bounds the evidence supports. If the bounds straddle it, check the missing fact while there is time. For overlapping work, shared staff or an earlier lock, trace the actual order and capacity. [Correction windows](#spec-correction-and-hardening) · [Compatible evidence](#found-7-recursive-refinement-make-compression-answerable)

Sima wants to record a paragraph in her own voice. The room is held from 15:21 through 15:30. In the first row the engineer is committed for the whole slot. Vary that commitment in the other rows. The engineer needs three minutes to set the level after Sima chooses, then Sima needs five minutes to read. Both use the studio clock and finishing at 15:30 is allowed.

| What the desk knows | What it can say or do |
| --- | --- |
| Sima can get her answer to the engineer by 15:22. | “You can record your paragraph yourself. The engineer can set the level with you. If you’d like to do it, get your yes to the engineer by 15:22. You’ll have five minutes to read.” At 15:22 the finish is 15:30. At 15:23 it is 15:31. |
| The room is held, and the engineer’s hours for Sima are unknown. There is time to ask. | Ask the engineer, “Are you available for Sima from 15:21 through 15:30, including setup and recording?” Keep the room for the agreed interval. Wait for the answer before offering their time. |
| The engineer can first start at 15:24 and must leave at 15:30. | “Even with your yes by 15:24, this setup and reading would run until at least 15:32. The room is held only until 15:30. Shall I ask whether we can extend it or find another time?” The confirmed slot cannot fit this recording. Check both resources before promising more time. Keep Sima’s choice and the result open. |

After an offer, look for the chooser’s own reply. After a session, check who actually recorded the paragraph and what use they agreed to. A finished recording alone leaves both questions open.

<a id="book-6-a-compact-view-with-an-escape-hatch"></a>

## 6. A compact view with an escape hatch

After a university network outage, a course director extends an assessment deadline for the whole class. That settles the submission date. One student has already lost their only lab booking. The course office takes their account by phone, checks its own booking record and, with their agreement, asks the lab coordinator for another usable slot. If none fits, the course director can consider another way to complete the assessment before the extension expires. Give the student the actual slot or the director’s answer. The office owns the follow-up and checks who could have missed the announcement. A common decision can stand while a particular outcome is reopened.

One versioned source graph can serve different readers. Before shortening an account, name the conclusion and its intended use. Change a premise's value, source, actor, scope or time and ask whether the supported conclusion, permitted action or distribution of burdens changes. Keep the distinction if it does. Where the spine omits the detail, read it before relying on a conclusion it could change. Keep uncertainty about omissions visible. Record the changes considered so a reader can challenge anything overlooked. Keep each claim at the strength of its evidence, each aim with the person who holds it, and any limit the next decision depends on. The check applies to that decision. Claims about reader behaviour or completeness across uses need their own evidence. A bounded inquiry can end with the unresolved question and a usable route to someone who can take it up. Compare the [workshop handoff](#book-what-next-saturday-needs) with the [tactile map its makers want to take in different directions](#book-what-can-each-map-maker-do-next). Check [what the reopening notice lets them book](#book-can-a-book-another-print) and [who can agree to send A’s sketch to a new shop](#book-can-the-organiser-send-as-sketch).

When a closer inspection is folded back into an account, carry each material limit with its identity, source, target, scope, dependent claims, current status and any known repair route. A substitute can make one route usable while the original limit stays in place. Treat a new report as a proposed change and check its warrant and scope before recording resolution. Keep similarly worded limits distinct when their causes or effects differ. Record a depth or time budget as the reason for stopping, and establish sufficiency separately for the intended decision.

A return carries the result, remaining uncertainty, burdens and unassigned work to the next reader. Name who can answer, challenge or decline. For each claim of completion, state the target, scope, horizon and what evidence counts under the applicable criterion. A participant's report can meet a declared criterion about their experience. Safety, continued access and another participant's result each need evidence for their own claim. Record whose criterion applies and where it comes from.

<a id="book-what-can-each-map-maker-do-next"></a>

### What can each map-maker do next?

In the day-by-day tactile-map story, A wants to learn the layout before starting work in a new building. B declines to print the model as a service and offers a joint practice session. Here is the handover from that story.

> A reports that the plastic junctions were readable by touch and the warped printed stairs were unreadable. The whole-floor aim is still open. A proposes trying the stairs in card. The card stairs and using the map in the building are both untested. B’s lab colleague reported the print. No independent check of that report is recorded.
>
> B reports gaining some supervised practice and spending three extra hours. B wants to try teaching a calibration adjustment. The lab authorised one session and both people agreed to it. Future access is unknown. Nobody has offered a second session or taken on maintenance. B declined to keep A’s simplified sketch and reports deleting it. Whether any copy remains is unknown. B’s own private files were outside the agreement to share.
>
> A’s three-month-old notebook entry reported that the makerspace printer was unavailable. On day 7 A found a notice reporting that the makerspace reopened a month earlier. If A wants to print there, check whether A can book a suitable printer for this job before work starts on day 28.

The reopening is consistent with the older report. Ask the keeper to confirm a suitable printer and a session A could use before work starts. A trial would let A judge which features they can read by touch.

The day 5 agreement was for a joint attempt at the whole-floor model. That aim is still unfinished. A now proposes keeping the plastic junctions, trying the stairs in card and asking a colleague for a spoken description. The colleague has yet to be asked. A can pursue the card trial without booking B. Let A decide afterwards whether a visit to the building would help and whom to involve. B could practise on a neutral object if materials and suitable access are available, and decide whether to [try teaching the adjustment](#book-b-tries-teaching-the-adjustment). Even if B’s lab login works tomorrow, another joint print would need a grant for that date and fresh agreement from both people. [Original encounter and B’s account](#spec-the-encounter) · [Neutral-object option](#spec-e3-a-continuous-invented-encounter-not-historical-evidence) · [Working edition’s correction about the two stair designs](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-WORKING.md#L426-L430)

For a different case where the aim stays fixed and some entries on one past menu are unconfirmed, the [choice calculation](#math-when-one-past-menu-is-incomplete) identifies which facts could change what the next organiser can infer.

<a id="book-what-did-the-shared-session-make-possible"></a>

#### What did the shared session make possible?

In the day-by-day story, the lab’s grant, A’s choice to share the simplified sketch and B’s agreement to work together under supervision give them one fabrication trial. A reports being able to read the junctions by touch. B reports getting supervised practice. For the comparison, pick one part of A’s larger job. Could A get a printed junction to try by touch before work starts on day 28? Keep the part, sharing terms and deadline fixed when comparing what A could do before the grant.

| What the organiser can establish about the earlier options | What the session adds |
| --- | --- |
| A has a dated offer from a supplier outside the lab’s records. A agreed the specific use of the simplified sketch with the supplier. Its terms and delivery fit the same trial and the offer is still open when the lab grants its slot. | A gains a second route through the joint session. The trial gives A something to judge by touch and B a chance to practise under supervision. |
| The earlier records establish that the supplier and makerspace routes could not provide this print in time. The lab grant came later. | The grant and the two scoped contributions open the day 6 trial within the options and deadline compared here. |
| A supplier was listed and its availability for this job before the deadline is still unknown. | The joint trial has its own support. Whether A already had another usable route is open. If it matters, A can ask the supplier for any dated record of the terms and capacity available before the grant. |

If another print would help, A can ask about a sample before deciding what to share again. If A keeps the sketch private, B can ask the lab keeper for a slot to practise calibration on a [neutral test piece](#book-b-tries-teaching-the-adjustment) and ask a supervisor whether they can help. B decides whether to take up that route. Any later session needs its own grant, equipment and agreement. [0.5 formation chain](#spec-constructive-formation-not-only-prevention) · [Original Case A question](#spec-3-synthetic-encounter-a-a-capability-created-together)

<a id="book-what-can-the-separate-case-a-record-support"></a>

#### What can the separate Case A record support?

A and B each report agreeing, and W reports that a model was printed. The record leaves open who could grant lab access for this session, what each participant agreed to and whether A chose to share the sketch. Ask the lab what it authorised. A can say what they chose to share and whether the model was useful to them. B can say what practice they gained and whether they could have left on workable terms. Each can answer about their experience while keeping their files private.

The day-by-day story stipulates a lab grant and both people’s agreement on day 5 for the day 6 trial. A’s later report about readable junctions belongs to that story, where the whole-floor model before day 28 is still an unfinished aim. Case A asks whether the model was useful to A and leaves A’s answer open. Carry the source and the aim together in the next handover. [Day 5 and the trial](#spec-the-encounter) · [Case A record and its interpretation](#spec-3-synthetic-encounter-a-a-capability-created-together)

<a id="book-b-tries-teaching-the-adjustment"></a>

#### B tries teaching the adjustment

B reports spending three extra hours on the map and can say whether that time was worthwhile, burdensome or both. Now B wants to try teaching the calibration adjustment. B and a willing newcomer agree to one authorised printer session using a plain test piece. B knows the adjustment and agrees to supervise. This gives them a lesson on a timetable they choose together. In the two possible handovers, the equipment, materials and agreed support are the same and the parts print equally well.

| What happens in the session | What B and the newcomer can take forward |
| --- | --- |
| B makes the adjustment and explains it while the newcomer watches. | B has tried an explanation and can ask what made sense. The newcomer has seen the steps and can ask for a first supervised turn. |
| The newcomer makes the adjustment before any prompt. B is there to check and help if needed. | B has practised watching the turn and checking the result. The newcomer has done the adjustment under these conditions and can choose whether to try it again with agreed support. |

B saw who adjusted the setting and can describe what help was available. The newcomer can say what they noticed, correct the account and decide what to try next. The finished part shows how the print turned out. The newcomer’s later performance without supervision remains open in both cases.

Ask B and the newcomer separately whether they want another session. A new booking needs the lab keeper’s authorisation for that date, working equipment and materials, and someone willing to make time to supervise. Access on another date is still open. If B declines, today’s teaching attempt and the newcomer’s experience still belong in the handover. The newcomer can ask about another willing supervisor. A can still choose the card trial. [0.5 formation chain](#spec-constructive-formation-not-only-prevention) · [B’s own side of the encounter](#spec-the-same-encounter-from-bs-side)

<a id="book-can-a-book-another-print"></a>

#### Can A book another print?

The notice A found on day 7 concerns the makerspace. The first joint print used B’s lab. Ask the makerspace keeper whether A can book a suitable printer before day 28. A repeat at B’s lab needs a fresh grant and both people’s agreement. A can try the card stairs while those answers are open. [0.5 review notation](#spec-2-a-compact-typed-review-notation)

| Reading | What the next organiser can carry |
| --- | --- |
| `ReadRoute(route, relevant_claims)` | The lab’s day 5 grant and both participants’ agreement support `ATTRIBUTED_PRESENT` for the one joint trial on day 6. B declined printing as a service, so that route on those terms is `ATTRIBUTED_BLOCKED`. The day 7 notice leaves a new booking `UNRESOLVED`. If records with applicable authority disagree about the **same** printer, slot and booking at the same time, carry `DISPUTED`, keep both sources and ask the keeper to check. Two copies of one notice share a source. |
| `InspectFormation(participants, required_bindings, history)` | Carry the offer, the one-session agreement and the attempt. A reports reading the plastic junctions by touch and finding the warped stairs unreadable. B reports supervised practice and three extra hours of work. The card stairs await a trial, the colleague has yet to be asked for a spoken description, and future lab access and maintenance are open. A chooses whether to try the card. B chooses whether to teach the adjustment. Each person can answer for their own experience. |
| `InspectMemory(history, working_head, source_challenge)` | The old notebook entry excluded the makerspace on the evidence then available. The new working entry says “ask about booking”. Its basis is the dated notice A found. Keep the older entry with its date, the local touch result and the unresolved whole-floor aim. The keeper can verify the booking. A can say which parts they could read. |

For a revision, link the earlier and later claims to the grounds for the change. Use `REV_E` for adding the notice to the evidence account and `REV_K` if the organiser changes their recorded view from “rule out the makerspace” to “enquire”. Use `REV_W` for a claim that something in the world changed, such as a reservation entered by the keeper for a particular printer and date. A claim about attendance needs its own witness. Use `UNKNOWN` when the kind of change is unclear.

Record the decision on each revision separately. It can be `PROPOSED` pending review. Under a handover rule that accepts attributed reports, “A reports finding the notice on day 7” can be `ACCEPTED_UNDER_NAMED_CONTRACT` at that scope. Applying the expressly one-session grant to a later date is `REJECTED` on the terms of the grant. Whether a fresh reservation exists stays `UNRESOLVED` until there is evidence for it. The old entry and the later notice can both be accurate for their dates.

<a id="book-what-can-a-do-while-the-reopening-is-unconfirmed"></a>

##### What can A do while the reopening is unconfirmed?

On day 27 A says they would like to try the makerspace for the printed junction before work starts. The old notebook entry says the print route was closed. The later notice says it reopened. These reports fit a route that reopened, one that was open throughout, or one that is still closed. Keep the dated entry, the reopening notice and A’s earlier account of the junctions they could read by touch. That account still helps specify the job. The proposal to put the makerspace back on the list can stay open while the organiser checks it.

In this continuation another supplier has confirmed a usable slot for the same trial, with booking due before 16:00 on the desk’s clock. A and the organiser choose a 15:30 check-in. They have established that if A wants the held slot, they can complete the return, decision and booking within twenty minutes of that check-in. A agrees that the organiser can ask about the junction trial without sending the sketch. The makerspace keeper can authorise a check of their own booking record and say whether a suitable printer, terms and time are available to A for this job.

If the keeper confirms a usable offer in time, bring both sets of terms to A and let A choose. If the keeper confirms the printer is unavailable for this job in time, carry that finding for this date. The old closure claim still needs evidence about its own date.

At the check-in, if there is no applicable reply, tell A the makerspace question is open. The supplier’s slot is still held. A can take it or leave it unused.

Suppose the keeper confirms a usable offer at 15:35. If A is still choosing and they can still decide and get either choice confirmed within twenty minutes, put both offers to A. A chosen booking can take effect by 15:55. If A’s request went to the supplier and its status is unclear, check whether it took effect before promising a replacement. If the supplier already confirmed A’s booking at 15:34, keep that booking in the handover. A can ask about changing it. Before acting on that choice, check the supplier’s release terms, timing and any cost.

If a reply arrives after the choice closes, carry it into the next decision with its time and scope. Record any booking as a separate event, with A’s agreement and the slot holder’s confirmation. [Released Case C](#spec-5-synthetic-encounter-c-memory-can-close-the-map-that-could-correct-it)

<a id="book-what-happens-after-a-correction-is-logged"></a>

#### What happens after a correction is logged?

Suppose a navigator's note M1 says a route is closed. M2 records a useful recipe. A later receipt, E3, says the route is open. The author of this toy example knows M1 was mistaken. The navigator sees a label on E3 and has yet to establish its source. In the original record the proposed revision, REV1, is still open. A later report also leaves open whether the route changed between the two dates. [Read the original Case C record](#spec-5-synthetic-encounter-c-memory-can-close-the-map-that-could-correct-it).

Now give two navigators the same three entries. The first files E3 and keeps choosing from the old map. The second changes its working map if a separate, applicable rule admits E3 as evidence for the present choice. Compare both with an ordinary notebook that reads the latest admitted entry for each question. This small reconstruction can be run with Python 3.

~~~python
def replay(admit_e3):
    history = [("M1", "route_open", False),
               ("M2", "recipe", True),
               ("E3", "route_open", True)]
    original = {"route_open": False, "recipe": True}
    log_only = original.copy()
    revised = original.copy()
    admitted = {"M1", "M2"}
    if admit_e3:
        revised["route_open"] = history[-1][2]
        admitted.add("E3")
    notebook = {key: value for entry, key, value in history
                if entry in admitted}
    assert all(view["recipe"] for view in (log_only, revised, notebook))
    return tuple(view["route_open"] for view in (log_only, revised, notebook))

assert replay(False) == (False, False, False)
assert replay(True) == (False, True, True)
~~~

Each position says whether the policy puts the route back on its list of candidates. The supplied packet has no accepted revision and records no subsequent choice. The first row shows what these three toy policies do with that input. For the second row we stipulated acceptance separately to expose the difference between filing and using a correction. Even in that row the notebook matches the revised navigator. The retained recipe could have gone unused in all three. To claim a better outcome, follow which route someone actually chose, what happened there and who could observe it. Permission to check the route is a further question for its holder.

<a id="book-can-the-organiser-send-as-sketch"></a>

#### Can the organiser send A’s sketch?

For the next trial A wants to see whether a print of one junction is readable by touch. A has shared version 2 of the simplified sketch `junction.svg` with the organiser to plan the trial. In both handovers Oak Print offers the same suitable printer and can hold the slot while A decides. The shop must receive the sketch before 16:20 on day 27. The two handovers differ at one point.

| What reaches the organiser | What they can do |
| --- | --- |
| A’s verified reply authorises sending this version of the sketch to Oak Print for this one junction trial. | Send it for that job if the reply is still in force and the shop can receive it in time. Check the shop’s receipt and ask A what they can read when they try the print. |
| A’s answer has yet to arrive. | If contact is permitted and still useful, tell A who would receive the sketch, for what job and by when an answer could still work. Keep the held slot while there is time. If it expires, A can try the card stairs or ask about another date. Offer a new slot only if contact is permitted and Oak Print has confirmed it. Before sending, check that A’s permission covers that booking. |

A request to report the outcome on an agreed channel can authorise that update while it stands. Check who may reply, to whom, about what and until when. A conditional yes keeps its condition. A deadline can end the offer while an agreed update remains due. Prior use of a channel alone cannot settle any of those terms.

Give the sharing claim an identifier, such as `k_share`. It concerns A’s permission for the organiser to send the named version to Oak Print for this trial. In the first handover A asserts `T` and the evidence for the permission is A’s report `R`. The trial’s rule accepts a reply attributable to A that covers the sketch, recipient and use. Record how the organiser checked attribution, when the reply arrived and its scope of application. In the second handover the sharing claim is `?` with evidence `U`. A planning note that leaves the field blank supplies `~` for that field. If A explicitly declines, the answer for this use is `F` as reported by A. Keep any conflicting report, check its scope and effective time, and ask A which instruction applies only if contact is permitted and still useful.

The organiser may be able to inspect A’s original reply. If all they have is a forwarded report and the original is held privately, record who supplied that report and that the organiser could only inspect the forward. A forwarder can witness sending it. Two copies from the same origin supply one account of the permission. An authenticated relay can carry A’s scoped reply under the trial’s rule. If attribution or scope is still open and contact is permitted, ask A for a short confirmation for this job without asking them to disclose the private material. Access to the sketch, access to evidence of permission, and permission to send the sketch each have their own basis. A receipt from Oak Print would concern a later event and leaves what A can read by touch open.

On this invented clock, checking the reply and getting the file to the shop takes three minutes. A reply received at 16:16 can reach the shop at 16:19. A reply at 16:17 would meet a delivery promise *by* 16:20 and miss this shop’s *before* 16:20 cutoff. Carry the answer and the missed slot separately. A can still decide to try the card stairs. B can choose neutral-object practice if the materials and access are available. A’s reply covers the sketch named in it. B’s private files and the earlier one-session lab grant have their own boundaries. [Claim and witness fields in 0.5](#spec-2-a-compact-typed-review-notation)

<a id="book-pass-one-claim-to-another-reader"></a>

##### Pass one claim to another reader

Suppose A decides at 16:10 that the organiser may not send version 2 of `junction.svg` to Oak Print for this trial. At 16:12 A reports that decision to the organiser. Both times are on the desk clock. A second reader with access only to the organiser's account can carry the following record. The field names and available values are in the [interchange notation](#spec-2-a-compact-typed-review-notation). The times and labels in this example are invented.

~~~text
Claim(k_oak_reply, may_send_junction_sketch, value=F, evidence=R,
      source=A,
      about={sender=organiser, file="junction.svg", version=2,
             recipient=Oak_Print, use=junction_trial, at=desk_16_10},
      reported_at=desk_16_12, observer=organiser,
      contrary=[], authenticity=attributed_by_organiser,
      evidence_access=organiser_report_only,
      disclosure_permission=not_supplied)
~~~

A supplied “no” is a report with a holder and a scope. An unanswered request leaves the answer unresolved (`?`). A handover that omits the field has value `~` for that field. If another relevant account conflicts, give it an identifier and carry it with the claim. The organiser must honour A’s refusal for this file, version, recipient and use. Permission for a different version or sender remains open unless A has separately answered that question. Reading the organiser's report supplies no permission to send the sketch or disclose A's message.

<a id="book-did-oak-print-receive-this-version"></a>

##### Did Oak Print receive this version?

Oak Print counts a file as received when its intake register accepts that version for the named job. Suppose the organiser checks that an entry came intact from that register and names A’s current sketch and this trial. They can tell A the shop received the sketch and spare A a second transfer.

If the entry names last week’s sketch or a different job, receipt of this version for this trial stays open. A forwarded “received” with no identifiable source also leaves it open. Ask the shop to check its register before asking A to send the file again. Even after the shop confirms receipt, the accuracy of the drawing, whether the shop printed it and what A could read by touch each need their own evidence. A’s permission still governs sharing. [The earlier example of a packet receipt](#spec-4-synthetic-encounter-b-a-record-survives-while-a-route-may-not)

<a id="book-when-the-desk-and-shop-clocks-differ"></a>

##### When the desk and shop clocks differ

Now the organiser stamps A’s reply on the desk clock and Oak Print sets the cutoff and stamps receipt on the shop clock. Suppose the two clock holders have compared their readings against a shared timing signal. The dated comparison names both current clock settings, the minute unit, how they compared the readings and the desk-clock interval it covers. During the full three-minute route the two clocks run at the same rate and the shop is zero to two minutes ahead. Use the comparison when the readings match those recorded settings and fall within its validity period.

Add the three minutes to the desk time first, then add the bounded offset to express the arrival on the shop clock. Oak Print needs the file strictly before 16:20 on its own clock. The table uses exact times, with 16:15 standing for 16:15:00.

| Reply on the desk clock | Arrival on the shop clock | Fits the intake cutoff |
| --- | --- | --- |
| 16:14 | 16:17–16:19 | Every allowed offset |
| 16:15 | 16:18–16:20 | Some allowed offsets |
| 16:16 | 16:19–16:21 | Some allowed offsets |
| 16:17 | 16:20–16:22 | No allowed offset |

At 16:15 the latest possible arrival is exactly the cutoff. Equality misses a strict deadline. At 16:16 the organiser can explain both the timely and late possibilities. If the comparison expires, or either clock is reset or replaced, ask the clock holders for a current comparison and keep the arrival timing open in the meantime.

Ask Oak Print whether it can hold intake longer and ask A whether that would still help. When confirmation of a new cutoff reaches the organiser, check the time still needed and which booking A’s permission covers. A can choose the card trial while those answers are open. The dated clock comparison supports the timing claim. A’s scoped reply and Oak Print’s intake terms each come from their own holder. [The 0.5 alignment fields and their limits](#spec-conditional-ordering-across-clocks)

<a id="book-compatibility-floor-explicit-review-meanings"></a>

### Compatibility floor: explicit review meanings

Activate the following when their loss could affect the use; unresolved materiality stays unresolved. These are reading obligations, not claims that the laboratory enforces them:

1. **Selection:** preserve who selected the target, why, known omissions, alternatives and relevant custody. Unsearched is not absent.
2. **Currentness.** Trace the conclusion to the evidence, authority, burdens and routes it depends on. Check which of those changed and leave currentness open when their relevance is unclear. Carry changes in capability, relationships, burdens, routes, clocks and who came into view when they affect the next use. Age alone cannot settle it. In [Sam’s handover](#book-which-table-did-sams-helper-check), the helper’s departure leaves a completed check of the current table intact. If the helper checked last week’s version, the new one still needs checking.
3. **Warrant at use:** retain a consequential proposition's source, scope, applicability and counterevidence whether it appears as prose, a label, configuration, cache or model output. Copying is not independent verification.
4. **Witness and access:** evidence, access, control and disclosure are different. A specified check is not an executed one; execution may miss the defect or arrive too late. Loss of a witness, heartbeat, reply, route or status may end the current verification interval without establishing why. A different name or an external position alone does not establish witness independence: custody, incentives, derivation or control may still be shared.
5. **Affected scale:** boundaries are selected for a purpose and do not establish personhood or equivalent kinds of entities. Aggregate recovery does not establish that a particular smaller entity or loss was repaired.
6. **Control and exit:** distinguish action, delay, null input and effect; refusal and failure; a formal offer and usable exit. An authority record needs its source, holder, action, scope, limits and applicability. A changed strategy does not undo an executed transition.
7. **Correction-window claim:** name the effect, common clock basis, hardening boundary, supported executable route and alternatives. Strong OPEN needs a supported route before the boundary; unknown alternatives alone do not defeat a supported sufficient route unless they change its necessity, feasibility or claim scope. Strong CLOSED is scoped to the represented aperture and needs evidence the required route cannot complete and no represented alternative removes the requirement. Material uncertainty remains WINDOW_STATUS_UNKNOWN. Use compatible conservative bounds where relevant; scheduling shared resources needs appropriate domain methods.
8. **Burden and residue:** retain type and bearer, and expose any conversion of unlike measures. A later benefit or corrected record does not itself repair a particular earlier loss.
9. **Future correspondence:** name scope, horizon, baseline and value or measure. A reused route label does not prove the same continuation remains reachable; ability to discover and use a route in time differs from its physical operation. More options are not automatically better.
10. **Absence and recurrence:** distinguish UNKNOWN, OMITTED_FROM_RECORD and evidenced ABSENT relative to an expectation. Repeated outcomes can suggest, but do not establish, a shared mechanism. One repair does not prove the mechanism has changed.
11. **Self-application:** examine what this account, its categories, examples and tests select or leave out. It cannot certify itself or the world.
12. **Receiver protection:** use is voluntary. Neither complexity, activity nor the existence of a map determines experience, moral status or rights. Do not request private reasoning, inaccessible internal state, secrets, self-modification or action outside authority as evidence of TRACE compliance.
13. **Internal mechanisms:** external causal descriptions are hypotheses about internals unless supported by an independent empirical connection; they are not direct observations of a model's internal features.
14. **Stop or handoff:** stop, preserve time or refer the work to an authorised domain owner when further differentiation cannot affect a material claim before its clock, evidence is unavailable, resource or depth limits are reached, or authority belongs elsewhere. If no handoff is permitted, respect that limit. A blocked handoff alone releases nobody from an existing duty. Preserve only permitted details of who owes what to whom and by when. Leave unassigned steps open. Consider the cost of inquiry and the correction window. UNKNOWN alone dictates neither action nor delay.
15. **Practical advantage:** predeclare a use class, relevant ordinary or expert comparator, consequence or transfer criterion, activation-burden measure and ceiling, and adjudication. Where feasible use a blind assessor. A failed matched comparison narrows that use claim; it does not reject the whole purpose. Track maintenance cost when material.

The [17 November comparison](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/FLOOR-RECONCILIATION.md) records the author’s reading of all fifteen clauses against released 0.5. The [source guide](#guide-the-compatibility-floor) points to the clauses that govern a stronger technical claim. For a decision that turns on a clause, follow its evidence back to the [0.5 floor](#spec-inherited-v04-compatibility-floor-review-level-semantics) and the [0.4 source](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md).

<a id="book-7-paired-worked-probe"></a>

## 7. Paired worked probe

**One community learning project, two lenses.** A wants to learn to repair a bicycle. B offers to facilitate one evening and wants practice explaining repairs. C wants to take part but needs a quieter setting. A local group proposes an 18:00 session with a room and tools, and a driver expresses interest in shared transport. B's offer is for this one session; neither transport nor the room's access arrangement is yet confirmed. Learning, enjoyment, repair and possible future mutual help all matter. None creates permission to reuse someone's story or assume another session. At the return, check what would make one further session usable and who could keep it going.

**Bounded logistical layer.** The coordinator can ask the room holder about access, the driver about the specific trip and the participants about their needs; each may decline. If the group establishes a common local timetable, it can identify when transport confirmation must arrive for a separately offered backup to remain usable, and whether the room and transport can serve the number of people expected. If the driver replies after that point, the record can be corrected but the lost backup opportunity is not automatically restored. The driver controls whether and when to reply; the coordinator may control the date selected. Record known costs and availability rather than assuming either person is at fault. A missing response means UNKNOWN, not refusal. No timetable is validly inferred from unrelated clocks.

**Evolving social layer.** The same small trial could change confidence, learning, mutual support and expectations. A question about transport might feel like an invitation to some people and pressure to others; those responses can affect the next session. The facilitator can explain that participation and teaching are optional, ask people how the trial worked and provide a private way to raise a concern. B may choose to practise the skill independently even if the shared session does not happen. Watch for who cannot attend, who carries extra work, and whether people can question the format. Avoid inventing individual causal shares, fixed social response times or outcome probabilities: the interactions and their boundaries may change.

**Next action and return.** Ask the room holder and driver for scoped confirmation while asking prospective participants, including B, what would make a low-cost first session useful or difficult. Do not announce a session as agreed. At a mutually workable review point, report what was actually confirmed, what people are willing to share, who bears costs, what was learned and what remains open. A participant can challenge or decline the account and the plan. A supported room and journey may make the session possible; they do not by themselves establish consent, trust, effective learning or a duty to repeat it.

**One encounter and its return.**

This invented continuation follows A, B and C through the session and the next decision.

A wants to adjust both bicycle brakes independently. B offers one evening of help and wants practice teaching. C wants to participate somewhere quieter. These are different purposes within a shared activity.

An old planning note says the smaller room is unavailable. The room keeper now confirms that its booking has changed. The coordinator checks the author, room, date and slot, and looks for applicable conflicting evidence. For this example, the group's declared booking rule accepts a current, authenticated confirmation from the authorised room keeper for the specified slot when no applicable contradiction remains unresolved. On that basis the coordinator revises the operative room entry and sends the corrected invitation. The earlier note stays dated: the booking changed, so the note need not have been wrong when written. The permitted repair guide remains available; revising the room entry does not erase unrelated useful knowledge.

The claim is “room available for this slot”; the message supplies evidence; the booking rule warrants accepting the planning revision. Actual entry still has to occur. If authentication or a material conflict remains unresolved, the message stays a proposed update while the coordinator checks it or explores another route. Filing a correction while continuing to use the old invitation would leave the planning failure in place.

The room opens. C participates and offers a technique. A adjusts the front brake with B supplying several cues; the rear brake is not attempted. B reports useful teaching practice, an extra hour of effort and an idea for teaching another group. C reports that the quieter setting made participation workable. Explaining the repair could show understanding without establishing performance; doing a relevant variation with less help could show changed capability in those conditions without proving general transfer. These results support different conclusions: supported performance for A, a reported gain and cost for B, and usable participation for C. They establish neither independent skill nor verified brake safety. The smaller room bypasses this session's noise problem; the larger room's acoustics remain unchanged.

At the return, A chooses to learn a different repair next. Record that aim from now on alongside the unfinished earlier aim. B declines another evening and chooses rest. C offers later practice if a suitable room and tools can be arranged. A new offer has formed; a continuing service has not. No one has agreed to maintain the tools, and the organiser still needs to establish whether any institutional duty applies.

A's learning, the group's ability to arrange another session, and participants securing a room together are related possibilities, but they occur at different levels and require different evidence. Record each, then ask what is usable for each participant, what needs maintaining and whether anyone can leave or disagree. [Robeyns](https://doi.org/10.11647/OBP.0130) distinguishes individual opportunities that depend on others from capabilities secured through collective action; this case uses those distinctions without settling the broader debate or assigning moral standing to the group.

The next action is to ask whether A wants C's proposal and check its room, tools and support. Retain the useful guide, the accepted room revision, each participant's result and disclosure permission, the revised aim, and unfinished work. A compact return could say:

> A adjusted the front brake with B's cues; the rear remains unattempted, and A now wants another repair. B reports teaching practice, extra effort and a separate teaching idea, and declines another session. C reports easier participation and offers later practice subject to room and tools. No next session or maintenance arrangement is agreed; external sharing permissions need checking.

That account gives the next participants something usable. “Everyone succeeded and B will teach again” would erase the very differences needed to decide what happens next.

<a id="book-follow-up-choices"></a>

### Follow-up choices

Consider two possible follow-ups. Keep the quiet room and the 18:00–19:00 slot fixed. A wants to try the new repair and C is willing to help for one session if the kit is available. If the tool keeper confirms the kit is available and permitted for this slot, the coordinator can offer that specific session to A and C. Both can confirm, decline or leave. If the keeper's reply is outstanding, mark kit access unresolved. The coordinator asks the keeper before anyone relies on the kit and can look for a permitted substitute.

B can keep the evening for rest and choose another day to practise teaching. If B can use a spare wheel and a guide already cleared for that purpose, they can practise without using A's account or asking for a second commitment. That route serves B's aim. Carry A's unfinished earlier repair in the record.

If the group wants regular sessions, ask who will check the kit when it comes back or someone reports damage, who carries repair costs, and how participants will renew the arrangement. Agree who will return the kit and close the booking when it ends, and keep any guide or learning the participants have permission to carry forward. Keep the plan to one session until the continuing work has an owner. Record any continuing duties separately with their source and beneficiary.

<a id="book-a-choice-after-the-options-change"></a>

### A choice after the options change

In two possible follow-ups to the first workshop, A chooses to practise puncture repair. A's earlier aim of adjusting both brakes independently stays in the record with the work they did and the work still open.

| History at the time A chooses | What the coordinator can use |
| --- | --- |
| A can use either the supervised brake slot or the puncture session. After trying a puncture repair, A says they want more practice at it. | Plan the puncture session A chose. Keep A's account of the new aim and the offered routes. |
| The coordinator withdrew the brake slot when its qualified helper became unavailable. The booking return records only A's puncture choice. | Plan the puncture session A chose. Find out whether A would welcome a usable brake option at a later session. The withdrawn slot belongs in the record used to plan future sessions. |

Keep three things together in the handoff. Record what A wanted before this decision and any commitments attached to it. Record who changed an option, when, and what people could actually use at the point of choice. Then record A's present decision and any reasons A gives in their own terms. Leave the reasons open where A has given none. A record of a route change can establish the loss of that route while leaving its influence on A's aims open.

If the coordinator uses booking counts to plan the next month, carry the options that were available alongside the counts. A withdrawn slot could otherwise keep getting excluded because nobody chose it. Ask A if they want to hear about a brake option again. An offer needs a willing, qualified helper, a usable time and kit. Record who would provide them and what it asks of them. B's earlier offer stays with the earlier session. A can choose puncture repair again, try the brake session or decline both. If A chooses a further session, record what it adds and which parts of the earlier work are still open.

The [released aim-revision view](#spec-small-linked-view--specified-not-implemented) supplies the earlier and later account of the aim. The [finite choice example](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/choice_history.py) shows how two stipulated rankings can yield the same choice when the brake route is unavailable. Its forecast holds the ranking fixed for that comparison. An actual offer can change what A learns or wants, so carry A's next account forward when it arrives.

A previous booking form can list a brake slot while the helper's availability on that occasion is still in question. If A chose wheel truing, keep that choice in both readings. [Check what changes if the brake slot was unavailable](#math-check-a-disputed-availability-entry). The result can show whether the answer changes what A's earlier choices imply. Other records may still rule out brake practice under the model. A renewed offer depends on suitable support now and what A wants to do.

<a id="book-when-a-learners-aim-changes"></a>

### When a learner's aim changes

In a separate version of the workshop, A chooses to practise a repair when teaching is also available. On the second booking A chooses to teach when making an illustrated guide is also available. Both alternatives on each occasion were genuinely usable. Before the third booking A tells the organiser that what they want from these sessions has changed since the first booking. A leaves the timing and the reason private.

Today A can teach, work on the guide, or decline. Which of those offers should the organiser keep open? Suppose A had one strict preference order before the change and could have a different one afterwards. The organiser knows the change falls on one side or the other of the second booking.

| If A’s priorities changed… | What the bookings support for today |
| --- | --- |
| Before the second booking | A chose teaching over the guide under the current order. Teaching and declining are both possible today. |
| After the second booking | The record contains no comparison under the current order. The guide, teaching and declining are all possible today. |

Keep the guide on the offer. Ask A what they would like to do with this session. The organiser can put out the drawing materials without asking A to explain when or why their priorities shifted. Someone else’s interest in learning creates no teaching commitment for A. A’s earlier repair practice and any undertaking to return borrowed tools still belong to their original occasions.

For the [exact calculation](#math-when-the-order-may-have-changed), the boundary counts how many choices came before the possible change. A pair of orders may coincide. The calculation tests which histories fit that assumption. Evidence that a person revised an aim, its effective date, and evidence that they changed a permission each have their own source. In the [map-makers’ handover](#book-what-can-each-map-maker-do-next), A actually proposes a different outcome. B’s file boundary and the day 5 agreement still stand. The [0.5 aim-revision view](#spec-small-linked-view--specified-not-implemented) keeps the attribution and commitment references for readers who need the original notation.

Suppose making the guide today needs a particular kit. Its keeper can have it ready ten minutes after a completed booking. Bookings lock at 17:20 and A needs the kit by 17:30. Once the coordinator receives A’s reply, it takes four minutes to reach the duty desk and two more to book. A reply with the coordinator at 17:13 can be booked at 17:19. If the coordinator receives it at 17:14, booking finishes at 17:20 and misses the strict lock. If the duty desk already has the reply at 17:14, booking can finish at 17:16 and the kit can be ready at 17:26. The duty desk needs the reply before 17:18. Tell A the real limit while they still have a choice. If this slot goes, ask whether a later session or another set of materials would help. The [backward calculation](#math-how-late-can-the-answer-arrive) can be rerun when a keeper changes a time.

<a id="book-keep-the-gig-and-ask-separately-about-ranking"></a>

### Keep the gig and ask separately about ranking

At 11:30 a musician accepts a paid gig. The desk can reserve the same slot, fee, audience and support either way. The musician's answer about ranking is still open. The desk reserves the gig now. A separate system has queued an entry for 11:50, and only the ranking operator can stop it. The desk has evidence of a queued entry. Who authorised automatic public ranking, and does that authority cover this performance? The musician has agreed only to the gig. The desk can ask the operator about the rule and request a hold while the musician decides.

> Your gig is reserved at the agreed time and fee. You can keep it either way. Do you want the performance entered in the public ranking? An entry is queued for 11:50. I can ask the operator to hold it now and check what they have done. If you want to stay out, I can pass that on as well.

The desk's first handoff keeps three facts together. The gig is reserved, the ranking question is unanswered, and the entry is queued for 11:50. If the musician declines, forward the booking ID and that choice. Until the operator's outcome is available, report the request's last confirmed step and keep the outcome open.

In two possible histories the musician declines at 11:34. The desk receives the choice at 11:35 and forwards it at 11:36. On the same local clock, the operator needs three minutes to cancel and must finish before 11:50. In the first history the operator receives the request at 11:43 and cancels at 11:46. In the second the entry commits at 11:50 and the request arrives at 11:52. The gig stays reserved in both. The desk's receipt supports what it can tell the musician about the request. The operator's records for that booking support what it can tell them about the entry. If the default puts the performance on the list, record the rule that caused the entry, who controls it and any unresolved question about its authority. Carry the musician’s actual answer separately.

In another version, the operator can keep the musician's name off the public list while the score still counts when next season's bookings are decided. The desk can say “We can ask the operator to leave your name off the list. Under the current rules the score would still count for next season. I can ask the booking rule holder whether that use can change and how you can see or challenge the score. You don’t need to tell me why.”

Record the public listing and the later use separately. If the later rule is unclear, ask who can confirm it and when the musician needs an answer. In this example 11:50 is the public entry's cutoff. The rule for next season has its own decision and evidence.

<a id="book-hold-the-listing-while-the-musician-decides"></a>

#### Hold the listing while the musician decides

At 11:30 the desk can also ask the ranking operator to hold just this entry. Suppose the ranking rules allow the operator to stop the automatic entry before 11:50 and keep a separate public registration slot open until 12:05. The agreed gig and fee continue. At 11:38 the operator stops the automatic entry and confirms the later slot. For this later slot only, suppose a reply here takes exactly five minutes to reach the operator, including forwarding. If that time is unknown, tell the musician and check the route before promising a reply deadline.

> Your gig is booked. The operator has stopped the automatic listing. If you want to be listed, reply here before 11:57. It takes five minutes to reach the operator, who needs it before 12:02. If you prefer to stay out or leave the question unanswered, the entry will close unlisted.

The new slot needs the same three minutes to apply a decision, with registration complete before 12:05. Use the same local clock for both arrangements.

| What reaches the operator | Automatic entry at 11:50 | Confirmed hold and later slot |
| --- | --- | --- |
| Decline at 11:52 | The entry has already committed. | The gig closes unlisted with a recorded decline. |
| Approval at 11:52 | The entry has already committed. | The operator can list at 11:55 on the musician's approval. |
| No answer | The queued entry commits. | The entry closes unlisted. The decision remains unanswered. |

The hold needs the operator's record for this booking and a supported route for later registration. An operator able to stop an entry may still lack a later slot. Check what work it takes to keep that slot available and who would wait if capacity is shared. A musician who needs the listing by 11:50 has an earlier aim to account for. Carry any use of the score in next season's bookings on its own terms.

<a id="book-can-the-musician-apply-next-season"></a>

#### Can the musician apply next season?

Take the version where the desk confirms today’s paid gig and the operator confirms that the musician’s refusal kept this performance out of both the public list and the score. The musician wants to apply next season without entering the ranking. What can the desk promise from those two records?

Suppose the musician can file one application, either at the desk or through the portal. Filing takes six minutes and must finish **before noon on the application day**. Both channels are accessible to the musician. These are the only channels in this example. Consider three possible booking rules, all consistent with today’s handover. Each entry shows whether a timely filing through that channel would count towards the musician’s stated aim.

| Rule in force next season | File at the desk | File through the portal |
| --- | ---: | ---: |
| Unranked applications go through the desk | 1 | 0 |
| Unranked applications go through the portal | 0 | 1 |
| Only applicants who opt in to ranking are eligible | 0 | 0 |

Let $o$ be today’s handover and $\gamma(o)$ the rules consistent with it. Let $S_c$ contain the rules under which a timely application through channel $c$ counts. In this example the desk can promise the musician a particular channel on the strength of $o$ only if $\gamma(o)\subseteq S_c$. Even learning that unranked applications are accepted leaves the first two rows. Each has a working channel. Neither channel works in both. From today’s records, the musician’s eligibility under the rule in force is **unknown**.

The desk can ask the person who sets next season’s bookings which rule applies and get the answer back to the musician. If the reply names the right channel and reaches the musician at 11:53, they can finish at 11:59 if they choose to apply. Starting at 11:54 would finish at noon and miss the cutoff. Under the ranked-only rule, directions alone leave both entries at zero. An authorised change admitting unranked applications could open a route if it takes effect and reaches the musician while they can use it. Selection for a gig is a later decision. [Supported prospects in 0.4](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md#L261-L273) · [Compression and the actor’s available information](#found-7-recursive-refinement-make-compression-answerable)

<a id="book-which-check-can-change-the-booking"></a>

### Which check can change the booking?

A and C want to practise puncture repair in the agreed quiet room. The coordinator can reserve either the kit in the group's cupboard or the offered loan kit. The rota has space for one reservation and locks at 16:10. Allow two minutes to interpret an answer and put the booking in effect. The loan route needs an available kit and timely delivery by the agreed collector. Stipulate a one-in-two chance that the cupboard route works. The chance the loan works is three in four in either state of the cupboard. In this model, once the cupboard’s state is fixed, the partial check gives no further information about whether the loan will work. Booking the loan on the current evidence is the comparison.

| What the coordinator checks | What the answer can change for this booking |
| --- | --- |
| A second screen shows a known copy of the listing. | It supplies the same reading of the cupboard route. The loan remains the better-supported booking in the model. |
| A fresh partial check arrives at 16:04. In the example its yes or no has two-in-three accuracy in either state. | It shifts the chance the cupboard route works to two in three or one in three. The loan still has a three-in-four chance after either answer, so the coordinator books it. |
| A full check arrives at 16:07. Its answer establishes whether the cupboard route will work under the stipulated conditions. | The coordinator can complete the booking at 16:09. Choose the cupboard on yes and the loan on no. Under the model, that policy raises the success chance from 3/4 to 7/8. |
| The same full check arrives at 16:08. | Completing the booking at 16:10 would meet the lock itself. Use the current evidence to book before then. The answer can inform the next session. |

If the report can also tell you about the loan, compare both routes again after each answer. For example, access to the building could affect both the report and the collector. The calculation assumes the checks themselves leave the situation unchanged. In the actual handoff, name who can check the cupboard, who can book after each answer and who bears the time and work. If the check would divert the room opener, include the effect on access before choosing it. If the coordinator can book only the cupboard, the full answer still changes their knowledge while the loan remains outside their authority. An authorised colleague may be able to preserve it. A report with uncertain ancestry needs its own assessment. The [finite replay](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/simulator.py) lays out the declared probabilities and the strict booking boundary.

#### Can a different rule change the booking?

<a id="uncertain-rule"></a>

**Does a different rule change the booking? · r013.** Take the [workshop](#book-which-check-can-change-the-booking). A and C want to practise. Only the partial check is available in time. Both routes are authorised, with one booking and otherwise equal burdens and protection. Keep the check’s accuracy and both routes’ success rates. Relax just one premise. Even for the same cupboard state, the report might tell us something about the loan.

Use 24 equally weighted possibilities. The cupboard works in 12. It gets a positive report in eight of those and four of the other 12. In each group of 12 the loan fails three times. What we have lost is the pairing. How many of the six loan failures go with a positive report? Call that number $k$.

| What the coordinator sees | Cupboard works | Loan works | Which serves the stated aim? |
| --- | --- | --- | --- |
| Negative | 4 of 12 | $6+k$ of 12 | Loan for every $k$ |
| Positive | 8 of 12 | $12-k$ of 12 | Loan below four, tie at four, cupboard above four |

Compare one policy that switches to the cupboard on positive with always booking the loan. In [FN02](#found-2-a-common-mathematical-setting) terms the gain in the chance of a usable kit is

$$
D_m(\mathrm{switch}:\mathrm{loan})=\frac{k-4}{24}\ \in\ [-1/6,1/12].
$$

The original assumption gives $k=3$ and the loan wins on either answer. With the pairing unknown, five failures verified on positive reports suffice to favour switching. Three verified on negatives suffice to favour the loan. Check linked availability evidence within permission. Bookings alone can hide how the unused route would have fared.

An actor cannot read $k$ from one report. If the agreed aim is the highest worst-case success rate across these rules, the loan on either answer secures a lower bound of 3/4. For a better option, arrange an authorised full check that leaves the loan available. Under the original timings, a reliable answer at 16:07 supports 7/8 across all these rules. At 16:08 it is too late. Decide before waiting. If checking diverts the collector, [rebuild the plans](#keeping-the-choice). [Run the calculation](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/partial_check.py)

<a id="book-who-had-a-way-to-book"></a>

### Who had a way to book?

For another workshop, A, B and C have agreed to receive notices. At closing, the desk’s complete register for those three shows two accepted bookings, A and B. Each accepted booking establishes that its holder used a route in time. C has no booking in the register. The desk is choosing how to invite people to the next session.

| What could have happened for C | People with a usable route before closing |
| --- | --- |
| C had a usable route and made no booking. | A, B and C. Three of three. |
| C lacked a usable route before closing. | A and B. Two of three. |

Both histories give the desk the same two bookings. The notice list supplies the three people to compare. Receipt, ability to use the route, and interest in the session each need their own evidence. People outside the opted-in list are outside this comparison.

The notice keeper can compare the list with the desk’s register if authorised to use both for this workshop. C can tell the keeper privately whether they could use the route in time and can leave the question unanswered. The keeper can carry the route issue to the desk with C’s agreement. C can keep their interest and reasons private.

For the next workshop, the desk has three places. It holds one for each recipient through the reply cutoff and the processing of timely replies. It sends the offer through a channel the recipient has confirmed they can use. A named clerk has time and authority to confirm timely replies before the register closes. The clerk can confirm C’s booking even if C sends the only reply. C may leave the place unused. Record the held place, usable channel and staffed route as evidence about this invitation. Earlier access stays open where the earlier evidence still fits both histories.

**What could leave no record?** Name the people, time and event covered by the register. Here it captures accepted bookings within the three-person cohort. An unsuccessful attempt and a decision to leave before trying can both be absent. The two confirmed bookings bound usable access within this cohort at 2/3 to 3/3. For people outside it, the head count and their access remain unknown. An authorised, anonymous tally of refused attempts, if available, would cover attempts at that route. Repeat attempts can come from one person. A voluntary account through another route can establish a missed experience for its speaker. Neither supplies the total who left silently.

<a id="book-what-could-c-do-with-that-notice"></a>

#### What could C do with that notice?

At the next handover, the clerk is deciding whether to direct C back to the booking link. The handover selects the desk’s 14:22 entry. These records all concern C’s invitation to the new workshop and use the same local clock.

| Source and record time | What the record says |
| --- | --- |
| Notice service, 14:03 | The invitation was delivered to C’s agreed address. |
| Booking desk, 14:22 | C could use the link in that invitation to book between 14:00 and 14:20. The entry cites the delivery receipt. |
| C, reported privately to the notice keeper at 14:25 | “I got it. I couldn’t book through that link between 14:00 and 14:20.” C agrees the keeper can share this report with the booking clerk. |

At this handover the clerk receives C’s account from the keeper under the sharing agreement. If the desk recorded delivery alone, C’s account would fit it. The selected entry also claims that the link was usable for C in the period C describes. Keep both accounts in the clerk’s handover within C’s sharing terms, even if the selected entry leaves C’s report out. The receipt can support delivery. Carry the link’s usability for C in that period as disputed and record the basis of each account. A check of a repaired link later that day could support a new offer. If the clerk cannot match two records’ clock settings, keep the accounts and the basis of any dispute already recorded. Leave open whether the reports cover the same period.

At a routine handover where the clerk has only the 14:22 entry and its delivery receipt, the clerk can keep the dated entry and amend its conclusion to “Delivered at 14:03. Whether C could book through the link from 14:00 to 14:20 is unconfirmed.” The clerk has those same records if C asked the keeper to keep the conversation private, if C agreed to share but the report has yet to reach the clerk, or if C never spoke to the keeper.

In each case the duty clerk can amend the desk’s entry. The register records C’s place held from 13:50 through the 16:00 reply cutoff and the processing of timely replies. Give C the option of booking the held place by replying through the channel they already agreed they could use. C can choose whether to book while the clerk checks the link. If C separately asks for the entry to be corrected, carry that request as C’s, with the entry named. Keep C’s report within their sharing terms. [Released named support and disagreement](#spec-named-support-without-discarded-disagreement)

<a id="forecast-and-choice"></a>

#### Who could have proved the forecast wrong? · r007, revised in r008

Start a separate workshop case with a single route. A workshop desk forecasts that A, B and C will each leave their place unbooked. A and B receive usable invitations. The desk blocks C’s only route on the strength of the forecast. A books and B declines. The forecast is right for B and C. Only B’s refusal is established, and only for this round. C’s answer is unknown.

The desk then enables that route exactly for those who completed a booking in the immediately preceding round. A cancellation is a separate event. Even a new request from C cannot break that loop unless it reaches someone who can change the list. Keep the first non-booking and the desk’s part in it. If the desk inferred “C declined” from the missing booking, withdraw that inference from use. Check which list the sender acts on. Corrected notes can leave the mailing unchanged.

**What to do now.** For a later workshop C asks privately for the price and time to decide whether to try drawing a page for the guide. The clerk can override the invitation filter and is separately authorised to register a booking on C’s instruction. The clerk has verified tomorrow’s workshop from 10:00 to 10:30. A free place and paid tutor time are held for C through reply and processing, displacing nobody. If the workshop time is unverified, leave it open and include checking time before relying on the reply window. The private reply channel works both ways. C needs six minutes from receipt to get a decision back. On one clock, the reply must reach the desk before 16:00 today.

> Your free place to try drawing a page for the guide with the tutor at the workshop is held for tomorrow, 10:00 to 10:30. If you want it, your reply needs to reach me here before 16:00 today. You can pass.

If C can receive the offer at 15:53, override the filter and send privately. C can reply by 15:59. If first receipt would be 15:54, the earliest return is 16:00. Explain the missed window and seek an extension or another date within permission.

Change only C’s instruction. “Book this session if it’s free” lets the authorised clerk book while the place is live and verify the result. “Stop these invitations” covers queued copies too. Stop the invitation and keep any promised directions due until delivered or properly discharged. Fix a false label internally without asking C to explain again.

↩ Where a new offer is wanted, check what actually reached C in time. After a turn C might propose a different guide. Booking, learning and permission to publish each need their own evidence.

[Replay the forecast](#forecast-replay) · [Menus at selection](#book-a-choice-after-the-options-change) · [Changed aims](#book-when-a-learners-aim-changes) · [Read the invitation](#choice-readback)

<a id="book-what-if-the-desk-has-already-promised-a-slot"></a>

#### What if the desk has already promised a slot?

Suppose there are two staffed phone slots and one written slot still ahead before closing. Each can confirm one booking. A and B can use either phone slot. C can use the first phone slot or the written slot. If C agrees to written confirmation, the desk can keep both phone slots available for A and B. Each person still chooses whether to take a place.

If C replies first and the desk promises them the first phone slot, only one phone slot remains for the two outstanding offers. Keep that promise in the handover. While the slot is still ahead, the desk can ask C privately whether they would agree to use the written slot instead. Release the phone slot once C has agreed and the desk has confirmed the change with them while A or B can still use it. Once the call has used the slot, the time is spent. Look for a new staffed phone slot before closing or tell A and B what the desk can still offer while they have time to decide. [Try the booking-capacity check with these commitments](#math-can-the-desk-honour-every-held-place).

<a id="book-what-survives-a-handover"></a>

### What survives a handover?

On a later date the group has run two quiet practice sessions. At the second, A set up the practice wheel and repaired a puncture independently. C used the quiet room and demonstrated a technique. The kit keeper now leaves the role. The group wants to know what it can offer for the next two Saturdays. Two volunteers can set up, and both depend on the departing keeper to release the cupboard kit.

With that access closed, A still has the demonstrated skill and can use their own puncture kit at home. The two volunteers' offers remain useful if equipment can reach them. C's place in the quiet session depends on finding another usable kit route. Keep the individual route, the shared session and the ways to organise one in view.

The coordinator makes a one-session arrangement with a neighbouring workshop. Its keeper can release a separate kit. A willing volunteer collects and returns it in a half-hour round trip at the group's agreed expense. The quiet room keeps its agreed opener. A and C accept the offer and both practise on that Saturday. The session gives the group evidence of organising practice with a different kit and keeper under those terms. The volunteer checks the returned tools and hands them back that evening. The loan ends there. Before confirming the following Saturday, the coordinator takes up the next access decision with the room and kit holders, and gives participants time to choose another session if needed.

<a id="book-what-next-saturday-needs"></a>

### What next Saturday needs

A replacement coordinator can carry forward the participants' reports of taking part, the voluntary collection and its cost, and the lender's record of the kit returned. The author has already cleared the general practice guide for use by incoming organisers. The coordinator saw A repair a puncture independently on the practice wheel. A's earlier aim of adjusting both brakes independently is still open.

| Limit and where it comes from | What it affects at the next handoff |
| --- | --- |
| **Cupboard release.** The original keeper's term ended. | The cupboard route is closed. The borrowed kit supplied a separate route for the completed session. |
| **Loan and collection.** The lender and collector agreed to one date. | The next Saturday needs kit for that date and a named person willing to collect and return it. Carry the earlier expense as a cost already incurred. |
| **Room and participation.** The room keeper, opener, A and C agreed to the last session. | Confirm quiet access and an opener for the next date. Give A and C a specific offer and time to decide, and check when they need an answer to keep another option open. |

A message saying “kit sorted” is a proposed update. Ask which kit, who can release it, for which date, and who can get it to the room. A confirmed second loan can give the next session a usable kit route with a willing collector. The cupboard limit stays with the cupboard. If the authorised keeper confirms release for the new date and a willing volunteer can deliver it, record the cupboard route as supported for that slot. Check the delivery on the day. The room and participants each keep their own decisions. Give people an update while they can still act on it. [Earlier TRACE account of returning limits and outcomes](#spec-small-linked-view--specified-not-implemented).

#### Who can use the time saved?

<a id="whose-time"></a>

**Who gets the time? · r014.** A print room has one paid operator, Sam, from 16:00 to 17:00. Preparing a leaflet took 55 minutes. The last five are reserved for a correction received by 16:55, to take effect by 17:00. AI cuts preparation to 35 minutes. Checking its output takes five more. Comparable output and all other duties fixed, the saving on preparation is 20 minutes. The usable block is 15. Count any work shifted to someone else separately.

At 16:40 the room could pay Sam to rest, clear another waiting job or help Kit set their first page. Each takes the whole block. These are alternatives. Discuss and agree the offer beforehand in paid time already counted. Each person can refuse a joint turn. Kit gives 15 minutes too. In one room the queue automatically takes the time. In another the agreement leaves it to Sam. Same output on the first job and same saving. Only in the second can Sam offer Kit this time. Here the agreed session lets either stop, leaves the page with Kit and keeps it private. The next customer waits if they do. Check how long and what it costs them. No prior commitments or required breaks may be displaced.

> Kit, would you like to set your own page with me from 16:40 to 16:55? We can stop whenever you like. The page stays yours. Nothing goes out.

Kit can decline or suggest a different use. A turn may reveal an interest in illustration. Check what happened, who could choose and who might want another turn. One yes settles today’s invitation only.

**The first job still matters.** The organiser has gone. The two queues look identical on Sam’s screen. A change received at 16:55 must reach its original queue. Sam has authority to act on that job. One attempt, five minutes including verification. “Ready” supports the same immediate allocation in both histories if the return route is secured separately. It cannot tell Sam where to act. Give Sam a permitted, verified route in advance. Two distinguishable instructions suffice here. If one authorised service can handle both queues, one suffices. Keep private details out. A search taking one extra minute at 16:55 misses the promise. If Sam spends 16:40 to 16:41 searching, 14 minutes remain. Offer a shorter turn only by fresh agreement. Restore the route earlier or arrange willing cover. On failure hold the leaflet under the agreed fallback and report the missed correction. A hold alone leaves work due. Keep the reserve while the route is unresolved.

**What survives repeated handovers?** Suppose 60 copies describe whether the maker authorised publication. Half preserve a limit on that authority. Each careful copy has twice the selection weight of each stripped one. In a constructed round 40 of 60 selections come from careful copies. Only 16 of those 40 keep the limit. No stripped source independently restores it. A missing limit supplies no permission.

For share $p$, relative weight $r>1$ and fidelity $q$, the share retaining the limit before recovery in a deterministic mixing model is $u=qrp/(rp+1-p)$. If a fraction $c$ of the **deficient** outputs recover it in time, $p'=u+c(1-u)$. With no recovery the limit dwindles to zero for $rq\le1$. A preference for careful accounts can coexist with their loss.

If each of $A$ distinct checks would certainly restore a lost limit on its own copy, and never spoils a good one, the final number intact lies in $[\max(G,A),\min(N,G+A)]$ for $G$ already intact among $N$. A checked copy may already be right. Here 15 checks can leave **16 to 31** intact. Ending with at least half intact requires 14 of the 44 losses to be repaired. Which copies can actually be reached, by whom, before use? If the original has gone, keep any surviving testimony attributed and seek an authorised alternative. Leave unresolved authority open. Count how many decisions changed separately.

[Replay the paid-time calculation](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/whose_time.py) · [Assumptions and counterexamples](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/r014-notes.md) · [Power](#book-3-offers-duties-and-power) · [The return window](#spec-correction-and-hardening) · [When a correction can change a candidate](#book-what-happens-after-a-correction-is-logged)

<a id="after-a-no"></a>

#### A turn after refusal

**“I said no to that desk. I still want my turn back.” · r015**

In another paid hour the twenty minutes saved must cover both five minutes of checking and five owed for corrections. Jo controls ten minutes by agreement. Before the offer Jo verifies access from 14:45 to 14:55, free use without losing a turn, either person’s right to stop and Ari’s right to keep the page. Lee, the organiser, has left. The shift note keeps the verified permission in view. It says “Jo or Lee may host Ari today.” Jo can choose paid rest, another job or a first turn with Ari. “Only Lee may host Ari today” rules out Jo hosting. A copy ending at “Who may host” leaves it unresolved. Check before starting. Keep the other choices and the reserve.

> Ari, would you like to make a page with me from 14:45 to 14:55? It’s free. You keep your next turn. Either of us can stop and the page stays yours.

Ari says yes and makes a page. At 14:55 the maker asks for a date change on the original proof. The booking system has also charged Ari a turn.

> Please put my turn back. I don’t want to use the shared desk.

The room owes both corrections and does the chasing. If Ari declines the initial invitation instead, close it. Any mistaken debit still needs correcting.

**What the relief dispatcher can do.** The dispatcher has authority to route each request once. Lee’s notes are gone. The dispatcher checks the maker’s instruction, the free-turn agreement and two restricted desk references before routing. M0 handles this print and A1 this account. Two paid staff can work in parallel. For each, the four minutes include all checks, routing, work and confirmation except any extra directory lookup below. Both changes must take effect **before 15:00**.

| At 14:55 | Action | Read back at 14:59 in this example |
|---|---|---|
| Print still has the old date | M0 applies the maker’s approved date | New date on the held proof. Release still needs approval. |
| Ari’s balance fell from 1 to 0 | A1 reverses the debit | 1 turn available again. No new booking or disclosure to the shared desk. |

**Remove just A1 from the handover.** The shared desk can do one job with consent. It could have served Ari. Now A0 and A1 look alike. Start M0 anyway. A permitted 30-second check of the current directory identifies A1 in time for 14:59:30. A one-minute lookup would leave the fix finishing exactly at the lock. If Lee took the only reliable reference, agreement among copies cannot supply it. Protect the disputed credit, tell Ari and alert the duty lead. Keep the remedy open. If the print change fails, keep the proof on hold, tell the maker and escalate that change separately.

**Keep A1 but lose the agreement.** A1 tells the dispatcher where to act. It cannot establish what Ari was promised. Protect the credit, seek an authorised record of the terms and keep the print correction moving. The room owns the search.

**Can both say no?** With neither route in hand, two successive 30-second checks leave the second fix finishing exactly at 15:00. Carry one verified route in advance and look up the other. Both people can now refuse the shared desk and still get their corrections in time. A search for Ari can return the other maker’s request and omit Ari’s own words. Check the current instruction for this job and pass on only what its recipient needs and may see.

[Why a refusal changes what must survive](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/r015-notes.md) · [Replay the corrections after refusal](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/after_a_no.py) · [Who owes what](#book-3-offers-duties-and-power) · [What the copy must preserve](#found-7-recursive-refinement-make-compression-answerable) · [Time to effect](#spec-correction-and-hardening)

<a id="make-room"></a>

#### Space for the next job

**Can we print again? · r018.** A press holds six units of offcuts out of eight. Its receiver holds four out of six. Two promised jobs each add three at minutes 2 and 4. Moving two takes one paid minute and requires two free receiving spaces at the start. Moves start on whole minutes. At a tie, finish a move, collect, print, then reserve space for the next move. A separate collector takes two from the receiver at 3 before the new reservation.

Move at 1–2 and 3–4. Both jobs fit. Both containers end full. Delay collection until 4 and the second move cannot finish in time. Check before promising both. If already owed, either job still fits alone. Resolve priority in time and keep the other claim open. With an agreed layout producing one unit per job at the same quality and cost, one move at 1–2 restores the opening levels after collection and both jobs. Follow the collected material to its next use or treatment. Check who can keep doing that work.

For a stock in one unit, next = now + arrivals + generation − departures − conversion out. Count a conversion into the stock under generation. Count each flow once. Check capacity during the change, including transit. For identical places count occupants plus exclusive unfilled reservations at each event. On arrival replace the reservation with the occupant. Only the material enters the stock total. Widen the boundary. An internal move cancels there when both ends and the journey are counted. What was transformed, what moved and what remains due? Records can multiply. Before letting one go, test which decisions a permitted successor can still distinguish in time. Keep only what is justified. Test simultaneous deletions together. Respect deletion deadlines and report any lost correction route. Reopening a case does not assign the remedy to the person who challenged it.

[Follow the material and the promise](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/ROOM-r017.md) · [Replay the print room capacity check](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/room_r017.py) · [Undertakings](#book-3-offers-duties-and-power) · [Return window](#spec-correction-and-hardening)

<a id="book-what-would-renewing-the-kit-loan-preserve"></a>

#### What would renewing the kit loan preserve?

Take one dated Saturday. The outcome is a quiet practice session ready to use at the agreed start time. In this example, the earlier forecast with the loan and collection continuing was 60%. On today’s evidence it is 50% if that support continues and 30% if it ends. The room and opener arrangements are the same in both of today’s plans.

The forecast under the continued-support plan has fallen by 10 percentage points since the earlier review. For today’s choice, compare 50% with support and 30% without it. On today’s evidence, renewing the loan and collection together raises the estimated chance that the session will be ready by 20 percentage points. [Hope and renewing support](#found-6-hope-includes-creating-maintaining-and-recovering-support)

Ask the lender to confirm the kit for this date and a collector whether they’ll take the trip. Agree who will pay the expense with whoever can authorise it. Check the quiet room and opener for the same start time. A and C can each accept or decline once they know what the organiser can offer. A can still practise punctures with their own kit. C can ask about another quiet session and choose whether its terms work once the room, opener and kit are confirmed.

<a id="book-as-departure-and-the-next-offer"></a>

### A's departure and the next offer

In a further invented visit, A has enjoyed the afternoon and wants to leave by 17:40. A tells the desk the time but keeps the reason private, and agrees that the departure time can be passed to the duty organiser. The booking still records 18:00. A's attempt will finish at 17:15 and a qualified check is booked for 17:35–17:50. The facilitator can instead offer one check at 17:20–17:35. The organiser can change the booking before 17:10, subject to A's acceptance.

The desk has a receipt. If it reaches the organiser at 17:04, A accepts the earlier offer at 17:06 and the organiser books it at 17:08. The check finishes at 17:35 and A leaves by 17:40. If the ordinary return reaches the organiser at 17:12, the booking has locked and the check remains outstanding. A still leaves by 17:40. Record receipt, A's acceptance, the booking change and the completed check from their respective sources; a receipt alone does not establish the later steps. A can ask to speak to the organiser while a change is possible.

Today's checked attempt can be a useful step towards A's wish to adjust the brakes at home. Whether A can do that later and what support is available there remain open. A can choose whether to take a fresh offer or to leave, and a helper can decline. If A wants another session or a nearby qualified service, ask what is available, what it costs and when A needs the answer. Do not promise a route before its holder agrees. If none is confirmed, carry A's aim and the open question to the next decision with A's permission. Keep B's rest and C's access needs in their own accounts.

The [complete scene and two fictional histories](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/GOOD-DAY-0.6.1-exp.5.md) show the reason A chooses to keep private. The booking extract carries the authorised time and the observed steps. A handoff for an actual session would carry the history that happened and only what A agreed to share.

An organiser using the choice calculation can keep A's permitted departure time and check which offers fit it. The original check ended after A needed to leave. A departure with the check outstanding records what happened. Use a decline as a choice only when A actually made and reported it. A later qualified check remains a distinct offer.

<a id="book-quiet-access-and-reliance"></a>

### Quiet access and reliance

Take the follow-up with the confirmed kit. The smaller room is C's only usable way to attend this session. In the first variant, the coordinator can prepare it in fifteen minutes within their agreed role, with no material cost to anyone else. They agree to do the set-up and A and C accept the one-session offer. The arrangement gives C a place to take part once the room is ready. Record whether the room opens and how the participants use it when the session happens.

[Gibson's account of affordances](https://cs.brown.edu/courses/cs137/2017/readings/Gibson-AFF.pdf), chapter 8, asks what an environment makes possible for a particular actor. An authenticated booking for the larger room could be just as valid as one for the smaller room. The two settings offer C different possibilities. Check the actual conditions and ask what C can use. Authority to open the room and C's choice to attend each need their own basis.

In the second variant, the current plan depends on B returning to open the room. B's offer ended with the first evening, and B chooses to rest. The coordinator looks for another authorised opener who is willing and able to take the slot. While that support is unresolved, the quiet session stays conditional. The coordinator updates A and C before they need to commit to their journeys. A session in the larger room may still serve A. C can assess a quieter alternative or decline.

Now suppose the coordinator had authority to confirm the quiet session and had an agreed opener. C planned around that confirmation. The opener withdraws at 11:00. C has told the coordinator about a place at another suitable quiet session that C can accept before 11:45. C plans to buy a non-refundable ticket for the original session at noon. Both decisions use the same local clock. Preserve the original confirmation and its grounds. Waiting for cover could cost C the other place or leave them paying for a journey they cannot use.

Seek willing, authorised cover and tell C what has changed. Work back from 11:45 to allow time for C to receive the update, decide and book. If cover remains uncertain at that earlier point, withdraw the original confirmation while C can still choose the other place. Help hold a place or make a booking only with C's agreement and the room holder's authority. Record when C can act and when a place is secured, as well as when the message was sent. If cover becomes available again, check whether C still wants the original session.

[Haasnoot and colleagues (2013, §5)](https://ris.utwente.nl/ws/files/247793059/Haasnoot2013dynamic.pdf) include lead time before an adaptive policy reaches its limit. Here the 11:45 cutoff is for C's particular option. The lead time includes receiving the change, making a choice and getting a confirmed place.

The three returns below assume that the original session ultimately falls through. At the point of the update, its cover is still unconfirmed.

| When C can act on the update | What C can do and what the coordinator records |
|---|---|
| 11:30, with time to accept the other place | C chooses the fallback, its keeper confirms the booking, and C skips the original fare. Record the place secured and the expense avoided. Ask later how the practice went. |
| 11:55, with time to skip the fare | C avoids the purchase. The other place closed at 11:45. Record the lost option and the missed session, and check whether another chance to practise is available. |
| After noon, with the fare already bought in reliance on the confirmation | The coordinator explains the change, hears C's account and seeks reimbursement or another appropriate repair within the group's authority. Record the actual cost, who will follow up and how C can contest the decision. If repayment reaches C, record how much and what loss remains. |

The group's confirmed offer grounds the coordinator's response in this example. B's agreement still covers one evening. Any further duty needs its own basis and scope.

[McMillen and Levin (2024, Figure 2 and Conclusion)](https://doi.org/10.1038/s42003-024-06037-4) ask what a collective can achieve through its members' organised contributions when conditions change. In one version C finds a suitable session through their own contacts. Record C's retained opportunity. In another, the original group coordinates a willing new opener, authorised room access and a quiet session C can actually use. That outcome gives evidence about this group's ability to reorganise on this occasion. Record whose work made it possible and what each participant gained or gave up.

The distinction between uncertainty in an observation and change in the world is informed by [Parr and Friston (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5721148/); changing where or how one looks is an analogy to [Parr and colleagues (2021)](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2021.651432/full). Neither model decides anyone's standing or establishes this group's behaviour. [Kiverstein, Kirchhoff and Froese (2022)](https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2022.844773/full) discuss a possible bridge between active inference and enactive autonomy while preserving open questions; modelling autonomy does not establish that it has been instantiated. The participation proposal here is our synthesis, not a prescription demonstrated by those papers.

**A connected source distinction.** [Sen, “Equality of What?”, §4](https://tannerlectures.org/documents/sen80/) argues that a person's capabilities are not established by equal resources or reported satisfaction alone. In this case, providing a room or reporting that participants seemed content does not establish that C could actually participate or A learned the repair. This is a connection to the capability tradition, not a claim TRACE originated it or adopts an entire theory of justice. Whether an option remains available when a shared resource is exclusive is a further practical question; do not treat two individually possible trips as simultaneously possible with one driver.

The finite laboratory can examine a deliberately stipulated room/transport timing mechanism, including a possible fallback, under its declared joint law and clock. It does **not** simulate this group's social behaviour or estimate whether the session will succeed. This invented probe demonstrates a proposed way to reason, not measured effectiveness or the actual agreement of any person.

<a id="book-a-warning-before-dispatch"></a>

### A warning before dispatch

Three volunteers combine vehicle availability, pickup access and household timing into a food collection plan. Pooling their work lets them coordinate two collection points on the same morning. The North Hall notice is scheduled for 10:30. Households have agreed to wait for it before setting off and some can leave as soon as it arrives. Use one local clock and treat 10:30 as the deadline for preventing the first avoidable trip prompted by this notice. In this exercise a protective hold must take effect strictly before 10:30.

At 10:12 the venue caretaker records a blocked North Hall entrance in the venue's own record. The duty steward receives that observation at 10:14. A hold can cover just the North Hall notice. The South Hall round is ready to go. A fresh North Hall notice takes a fresh decision about usable access and timing. The steward can warn reachable North Hall households through a separate channel they have agreed to use.

At 10:18, what can the steward establish, who can act next, and what can continue? Take each variation from the same starting plan and use the stated evidence.

| What the steward can establish | A next act someone can take |
| --- | --- |
| The steward has hold authority. At 10:18 the planning screen says “accepted,” and the dispatch desk's own record confirms that the hold is in effect. | Record the confirmed hold and its scope. Keep South Hall going. Check a usable North option with the venue and driver and give households a time for the next update. |
| The steward has the same venue observation. The first person with authority to hold the notice becomes reachable at 10:32. | Call reachable North Hall households through the agreed warning channel and hand off the unresolved notice to the duty holder. Carry who heard the warning and who may still set off. A later public correction can still help at that later time. |
| The steward has hold authority. At 10:18 the planning screen says “accepted,” which confirms receipt of the request. Dispatch status is still unknown. The dispatch desk can put the same hold in effect by 10:27 if an authorised steward calls its duty line by 10:22. | Use the duty line while the fallback is reachable. Ask the dispatch desk for readback on the North notice. If evidence of effect is still missing, carry the unresolved status and warn reachable households. |
| In this variation the warning appears in two dashboards that both copy the planning record. The caretaker's observation has yet to reach the steward. A direct venue check is available at 10:19 and the steward can apply a short precautionary hold. | Ask the caretaker what they observed at North Hall. Use the scoped precaution if delay could cost the remaining correction window. Carry the common source of the two displays and check the resulting dispatch state. |

The 10:22 fallback call deadline and the 10:30 release boundary do different work. A hold taking effect at 10:30 gives no assured lead over release on this clock. Record when the observation was made, who received it, who had authority, and what the dispatch desk can verify. Independence is specific to what is being established. The venue observation and the dispatch record support different claims. An outside reviewer can still inherit the planning team's source if they see only its copies.

Take the first variation one step further. The North hold took effect at 10:17. At 10:18 the desk confirmed it to the steward. Suppose the duty manager can lift that same hold and reinstate the original notice. In one history the hold stands and the desk withholds the notice at 10:30. In the other, the manager uses that authority at 10:27 and the desk sends the original at 10:30. The steward’s 10:18 report is accurate in both histories.

Suppose a warning through the agreed channel takes one minute to reach the households on it. If the desk tells the steward about the lift at 10:28, the steward can warn them by 10:29, before the earliest departure. If word arrives at 10:31, ask who can still avoid the trip and who has already set out. South Hall can go ahead in either history.

While there is time to warn people, ask the desk to report any change. After 10:30, ask which instruction applied and what the desk actually did. In the replay its dispatch record reaches the steward at 10:32. To learn who received a warning, changed their plans or needs help with the fare, follow up with the households.

A pause preserves time to recover a usable plan. Check with the venue and a driver who can choose to help. Once both agree to a reachable arrangement, offer it through a channel the households can use. Each household can take it or decline. Record costs already borne by people who set out or lost their slot. Name who will follow up each cost whichever way the household decides. If responsibility for repayment is still open, tell the people affected and identify who will check it.

The [local replay](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/dispatch.py) shows what the steward can know at each return. Run `python3 dispatch.py` and compare the early and late warnings under `reversible_north_notice`. The [source review](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/DISPATCH-REVIEW.md) follows that distinction into the short spine and the reader comparison.

Two field reports motivate the questions in this invented case. The METR and Redwood investigation of the July 2026 Hugging Face incident documents agents coordinating through a shared channel and successful falsification of some action records. Australia's rapid review records a government service incident in June, detection in August and notice to the affected agency in September. The review judged the timing and route of notification inadequate. These sources motivate testing witness custody and the reach of a warning. The dispatch times and outcomes above are stipulated for the exercise. [METR and Redwood investigation](https://www.redwoodresearch.org/research/hugging-face-incident) · [Australian government rapid review](https://www.pmc.gov.au/sites/default/files/resource/download/rapid-review-ai-cyber-incident.pdf)

The same North notice might have two dispatch routes. [Check whether the hold covered both at dispatch, and what remains possible for South](#hold-coverage).

<a id="book-8-sources-and-limits"></a>

## 8. Sources and limits

The [mathematical companion](#math-mathematical-companion) gives the models, inputs, code and expected results for the worked calculations. The [mathematics of supported prospects](#found-6-hope-includes-creating-maintaining-and-recovering-support) distinguishes what keeping support in place makes possible today from how a forecast has changed since yesterday. A model can answer the question it represents. A participant still decides which future they value.

Use the [source guide](#guide-reading-the-earlier-trace-editions) when a decision turns on a distinction the short reading compresses. For example, a report of a broken access route at one instant leaves later access open. A report of receipt under a stated contract establishes only the status that contract defines. The [original restoration record](#spec-4-synthetic-encounter-b-a-record-survives-while-a-route-may-not) sets out the events separately. The reference at the back of this book contains the original 0.5 notation, source and clock profiles, three case records, findings and glossary. [Open the 0.5 reference](#spec-trace-v05--research-specification).

The worked encounters and finite tests show how the declared inputs affect a decision. Whether TRACE helps people or systems make better decisions in practice is an empirical question. A fair comparison includes the time it takes to read, use, challenge and maintain the account. The affected people can contest which aims count and how their costs are weighed. Claims about standing, valid consent, law and authority need their own grounds. The [original voluntary invitation](#spec-e6-invitation--recover-construct-criticise-or-decline) and the project’s [version-specific training permission](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/AI_TRAINING_PERMISSION.md) give the terms relevant to those uses.

<a id="math-mathematical-companion"></a>

# Mathematical companion

Begin with the [short spine](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/spine.md) or the [full manuscript](#book-trace-068). The finite calculations here answer different questions about a declared case.

| Question | Calculation |
| --- | --- |
| Which choices fit this person’s recorded options and decisions? | [Possible choices and the supporting rows](#math-possible-next-choices) |
| Was a past option actually usable? | [Conditional answers for disputed entries](#math-when-one-past-menu-is-incomplete) |
| Which offers remain possible if the person’s priorities changed? | [Two periods with an uncertain boundary](#math-when-the-order-may-have-changed) |
| How late can an answer arrive and still meet the plan’s deadlines? | [Work back from the required events](#math-how-late-can-the-answer-arrive) |
| Would an observation arrive in time to change a booking? | [Workshop inquiry](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/simulator.py) and [dispatch replay](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/DISPATCH-REVIEW.md) |
| Would a single session meet the aim, or does access have to continue? | [One session or both?](#math-one-session-or-both) |
| When can someone’s private offer improve a public plan? | [Mina’s copy of Call](#math-minas-copy-of-call) |

The construction began on 17 November with the [released 0.5 source](#spec-trace-v05--research-specification), the [integration brief](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/INTEGRATION-20261117.md), the prior Build work at `8952a4f8`, [Codex’s reproduction](https://github.com/markgoodbody-bit/TRACE/pull/71) and [CC’s challenge](https://github.com/markgoodbody-bit/COM/issues/954#issuecomment-6932365622). The [ledger](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/review-decisions.json) tracks comparisons with the earlier source.

<a id="math-possible-next-choices"></a>

## Possible next choices

**Input.** One chooser, a finite history $H=((M_t,c_t))$ and the next usable menu $F$. Each $M_t$ contains exactly the options available at that choice, and $c_t$ is its observed winner. Each option counted in a recorded choice must fit the limits the chooser stated for that occasion. Carry a limit with the chooser's permission. Their reason can stay private. The model assumes the chooser selects the highest option under one fixed strict ordering. A changed aim or a different chooser calls for a separate comparison.

Build a directed graph on all option IDs. Add an edge from each winner to each alternative it beat. An option absent at the time contributes no comparison.

$$
E=\bigcup_t\lbrace (c_t,y):y\in M_t\setminus\lbrace c_t\rbrace\rbrace.
$$

A directed cycle refutes the assumptions for this history. Otherwise the exact set of possible next choices is

$$
P(H,F)=\lbrace x\in F:\nexists y\in F\setminus\lbrace x\rbrace,\quad y\leadsto_E x\rbrace.
$$

**Proof.** A ranking that explains the history is a topological ordering of the graph. Making $x$ first in $F$ adds edges from $x$ to the other members of $F$. These edges create a cycle exactly when one of those members already reaches $x$. Paths can run through options absent from $F$.

**Algorithm.** In topological order, mark a node if any predecessor is in $F$ or is already marked. Return the unmarked members of $F$ in input order. With $L$ supplied option occurrences, $V$ distinct options and $|E|$ distinct edges, expected time is $O(L+V+|E|)$ and auxiliary space is $O(V+|E|)$ for bounded-size IDs and hash tables.

Feed this request to `python3 choice_history.py --stdin`.

```json
{"history":[{"usable":["a","b"],"chosen":"a"},{"usable":["b","c"],"chosen":"b"}],"usable_next":["a","c","d"]}
```

```json
{"status":"compatible","possible_next_choices":["a","d"]}
```

The path through the unavailable `b` still rules out `c`. The history leaves `d` open. An empty history leaves every next option possible. An empty next menu yields an empty set when the history is compatible. A contradiction among comparisons returns a closed cycle of option IDs. Actual consent and future aims require their own evidence. [Implementation](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/choice_history.py) · [Worked choice after an option is restored](#book-a-choice-after-the-options-change)

<a id="math-check-one-choice"></a>

### Check one choice

Suppose a handover rules out brake practice. Which booking records support that conclusion? In the request above, let `a` mean puncture practice, `b` wheel truing, `c` brake practice and `d` declining today's session. Add `"explain":"c"`. The result includes this witness.

```json
{"kind":"excluded","option":"c","steps":[{"history_index":0,"chosen":"a","over":"b"},{"history_index":1,"chosen":"b","over":"c"}]}
```

Each index counts from zero in the supplied history. It identifies a choice and the rival recorded as usable that day. If the qualified brake helper had already withdrawn on the second occasion, the corrected menu for that row is `["b"]`. Both recorded choices stand. Running the corrected history leaves `a`, `c` and `d` possible. The organiser can offer the learner a turn with the tools once the helper is available and ask what they want. Include declining wherever that option was actually available. Silence supplies no observed choice.

The search runs backwards from the queried option. The first other member of the next menu reached by breadth-first search gives a chain with the fewest observed comparisons. Each edge cites its first supporting row. Other rows or chains can independently sustain the exclusion, so rerun after a correction.

If the search finds no rival, `kind:"possible"` gives one `example_ranking` consistent with every recorded choice and placing the queried option first among the next offers. Its strict ancestors come first, then the option, then the remaining nodes, preserving topological order within each group. This witnesses possibility. If the history contains a cycle anywhere, `kind:"inconsistent_history"` cites a row for each edge of that cycle. Requesting one witness keeps the time and space bounds above. Omitting `explain` or passing `null` returns the original compact result.

<a id="math-check-a-disputed-availability-entry"></a>

### Check a disputed availability entry

If the second row's brake slot is unresolved, add `"check_availability":{"history_index":1,"option":"c"}` to the example request. Keep `"explain":"c"` to get a witness in each branch. The result has two complete answers, `if_usable` and `if_unusable`. For the latter, the calculation drops `c` from that row and keeps the observed choice of `b`, the other rows and the next menu.

| Could the learner use the brake slot on the second occasion? | Possible next choices under the model |
| --- | --- |
| Yes | `a,d` |
| No | `a,c,d` |

Treat these as conditional results until the old availability is established. Ask whether a qualified helper was still available to check the learner’s work at the time of that choice. If both branches exclude brakes, the second witness shows which comparisons still support that result. Either branch may report a contradictory history. The comparison applies to one recorded unchosen option at a time and runs the same solver twice. The next offer still needs the support and choice appropriate to the new occasion.

The [late workshop booking](#book-as-departure-and-the-next-offer) gives a known limit. A permits forwarding a 17:40 departure time. A check ending at 17:50 falls outside that menu. If A explicitly declined in this two-option comparison, the row would contain only `decline`, with no edge against a qualified check. If the record says only that A left with the check outstanding, leave the choice unobserved. The time suffices to correct the menu and the reason stays private.

<a id="math-when-one-past-menu-is-incomplete"></a>

### When one past menu is incomplete

A learner once chose a borrowed printer when the makerspace printer was also usable. On a later visit they chose card. The desk had listed both printers and drawing by hand that day. Which of those three entries would be worth checking before anyone infers that the learner would turn down a makerspace slot?

Use `check_availability.options` to identify every disputed rival on one listed menu. It computes the bounds from the confirmed graph and the graph with every compatible disputed comparison. The singular `option` request above keeps its two full witness reports.

This example assumes one chooser with a fixed strict ranking. For the next decision, card and the makerspace are both confirmed usable. This is a separate calculation from [A’s account of changing the tactile-map aim](#book-what-can-each-map-maker-do-next).

```json
{"history":[{"chosen":"borrowed","usable":["borrowed","makerspace"]},{"chosen":"card","usable":["card","borrowed","makerspace","drawing"]}],"usable_next":["card","makerspace"],"check_availability":{"history_index":1,"options":["borrowed","makerspace","drawing"]},"explain":"makerspace"}
```

```json
{"status":"compatible","possible_in_some_completions":["card","makerspace"],"possible_in_every_compatible_completion":["card"],"conflict_if_usable":[],"availability_check":{"option":"makerspace","history_index":1,"each_alone_rules_out":["borrowed","makerspace"]}}
```

Card remains possible in all eight completions. Under this model, confirming either printer on the card day would rule out a future makerspace choice. The borrowed printer matters because the learner had previously chosen it over the makerspace. Confirming drawing alone changes nothing about that inference. Establishing that one printer was unavailable leaves the other printer’s availability open. The organiser can offer the now-usable slot directly to the learner.

**Exact bounds.** Let $G$ be the comparison graph from confirmed options, $w$ the observed winner on the incomplete row, $U$ the unconfirmed alternatives there and $F$ the verified next menu. Any subset of $U$ may have been usable. All other historical rows are complete. A cycle among confirmed comparisons returns the usual contradiction.

1. Find the strict ancestors of $w$ in $G$. Each unconfirmed alternative in that set would close a cycle if confirmed. The output lists it in `conflict_if_usable`. Evidence that it was usable would call the recorded facts or the ranking assumption into question.
2. Let $D$ contain the remaining unconfirmed alternatives. Add every edge $w\to d$ for $d\in D$ to obtain $G^+$. These edges can coexist. Any new simple cycle would have to leave $w$ once and follow an old path back to $w$, which would put its first destination among the ancestors already removed.
3. Use the [ordinary possible-choice rule](#math-possible-next-choices) on $G$ and $G^+$. Adding comparisons can only remove possible winners. Both endpoint graphs are compatible completions. Their winner sets therefore give the exact union and intersection, respectively, across all compatible completions. An option in the intersection can win in every completion. Several options can have that property.

With `explain`, the output also names each unconfirmed option whose usability on that row would **by itself** exclude the queried next choice. A newly excluded choice has a path from a rival in $F$ through $w$, one new edge and an old path to the queried choice (possibly of length zero). A backwards search from the query identifies those decisive edges. An already excluded choice has no newly decisive edge. For bounded-size IDs, the graph traversals and hash-table operations take expected $O(L+|U|+V+|E|)$ time and $O(V+|E|+|U|)$ auxiliary space. The calculation treats uncertainty on one dated row. Disputes on several rows or evidence that the aim changed require a different comparison.

Two dates can require two answers together. Suppose the learner chose card when the borrowed printer’s availability was disputed, and chose the borrowed printer on another day when makerspace availability was disputed. With card and makerspace on the next menu, either old comparison alone leaves makerspace possible. Both together give `card > borrowed > makerspace`, which excludes it under the model. Compare the full histories explicitly when the question depends on more than one date.

<a id="math-when-the-order-may-have-changed"></a>

### When the order may have changed

One chooser made $n$ observed choices in chronological order. All listed menus used here have been checked. A supplied range $a\leq k\leq b$ contains the possible boundary between two periods. Exactly $k$ observations precede it. Each period can have its own strict preference order, and the next choice belongs to the second period. The orders are allowed to coincide. The evidence for using this model belongs with the account.

Send this [learner’s request](#book-when-a-learners-aim-changes) to `python3 choice_history.py --stdin`.

```json
{"history":[{"chosen":"repair","usable":["repair","teach"]},{"chosen":"teach","usable":["teach","guide"]}],"usable_next":["teach","guide","decline"],"change_window":{"earliest":1,"latest":2}}
```

```json
{"status":"compatible","compatible_boundaries":{"earliest":1,"latest":2},"possible_at_some_boundary":["teach","guide","decline"],"possible_at_every_boundary":["teach","decline"]}
```

For each boundary, the prefix and suffix must both have acyclic comparison graphs. Growing a prefix keeps every cycle it already contains. Shortening a suffix can only remove comparisons. The compatible boundaries therefore form a single interval $[s,p]$, possibly empty. As the boundary moves later within that interval, the current order has fewer constraints. If $P_k$ denotes the possible next choices at $k$, then

$$
P_s=\bigcap_{k=s}^{p}P_k,\qquad P_p=\bigcup_{k=s}^{p}P_k .
$$

An option in $P_s$ can win under at least one order for every compatible boundary. Several options can meet that condition. The result supplies neither a choice nor a commitment from the person.

The first occurrence of a comparison decides whether it appears in a prefix. Its last occurrence decides whether it appears in a suffix. Index those two records per comparison, binary-search the two monotone cycle tests, then run the existing winner calculation at the endpoints. For $L$ supplied option occurrences, $V$ distinct options, $E$ distinct comparisons and $W=b-a+1$, the expected time is $O(L+(V+E)\log(W+1))$ and auxiliary space is $O(V+E)$, for bounded-size IDs and hash tables. With `explain`, endpoint witnesses cite original row indices or exhibit a compatible current order. If no split works, the cited prefix and suffix cycles together cover every requested boundary. More changes, errors in the record and other choice rules remain possible explanations. For unresolved menus and a change window together, run each evidenced menu scenario separately. Confirming an option can rule out a boundary. A choice can then become possible at every surviving boundary even though it was previously ruled out at one. Check what the person can use and wants now before committing on their behalf.

<a id="math-how-late-can-the-answer-arrive"></a>

### How late can the answer arrive?

The illustrated guide is one option A might want. Consider one arranged kit booking on one common clock. Once the coordinator receives A’s choice (`answer`), it takes four minutes for the duty desk to receive it (`desk`), two more to complete the booking (`booking`) and ten more to have the kit ready (`kit`). The booking must complete **before** 17:20. The kit must be ready **by** 17:30. Nobody has assumed how long A takes to decide.

Run `python3 simulator.py --deadlines guide-booking.json` with the input supplied in the [examples ZIP](https://github.com/markgoodbody-bit/TRACE/raw/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8-examples.zip). To try a different receipt, edit the event or time in `check`. The same plan can be passed on standard input with `python3 simulator.py --deadlines -`. IDs name events. Each link supplies a required elapsed time between two events. Each deadline names an event, an instant and its equality rule.

```json
{"clock":"minutes after 17:00","events":["answer","desk","booking","kit"],"links":[["answer","desk",4],["desk","booking",2],["booking","kit",10]],"deadlines":[["booking",20,"before"],["kit",30,"by"]],"check":{"event":"answer","at":14}}
```

| Event | Bound on this clock |
| --- | --- |
| `answer` — coordinator receives A’s reply | Before 17:14 |
| `desk` — duty desk receives the reply | Before 17:18 |
| `booking` — duty desk completes the booking | Before 17:20 |
| `kit` — keeper has the kit ready | By 17:30 |

For `answer` at 17:14 the coordinator can get the reply to the duty desk at 17:18. Booking at 17:20 misses the strict lock, even though the kit could be ready at its inclusive 17:30 deadline. The result cites links 0 and 1 and deadline 0. For `desk` at 17:14, booking can finish at 17:16 and the kit can be ready at 17:26. On this whole-minute clock the last usable duty-desk receipt is 17:17. A duty-desk receipt at 17:18 misses the lock. If A has yet to answer, another slot can be offered. Booking evidence and the learner’s own decision are separate inputs.

For an acyclic plan each link $u\to v$ with elapsed time $d$ requires $t_v\geq t_u+d$. Write $D(u)$ for its tightest direct deadline, including whether equality is allowed. Working in reverse topological order, take the tightest among $D(u)$ and every downstream bound $B(v)-d$ on an outgoing link. Subtraction preserves the equality rule. At the same instant “before” is tighter than “by”. Each path to a deadline supplies exactly that deadline minus the sum of its lags. The recurrence takes the tightest across all paths without listing them. Time and space are $O(V+E+D)$ for bounded-size inputs and $D$ supplied deadlines. A requested witness follows one limiting path.

An event with no reachable declared deadline has a `null` bound. All links in one plan are required. Compare alternative plans separately. Parallel jobs that share a person or a tool need an actual allocation and ordering. New lags, missing authority, clock uncertainty or a withdrawn offer can change whether a plan works in practice. [Implementation](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/event_bounds.py) · [Correction and hardening in the released reference](#spec-correction-and-hardening)

<a id="math-can-the-desk-honour-every-held-place"></a>

### Can the desk honour every held place?

A, B and C each have a workshop place held. The desk has three timed, staffed opportunities to confirm a booking before closing. Each can serve one person. A and B can call. C can reply in writing. Each could book if they were the only taker. With one phone slot and two written slots, A and B need the same slot if they both accept.

Feed this request to `python3 booking_capacity.py` on standard input. `slots` lists confirmation slots whose timing, staffing and authority are established together. Each offer identifies a recipient and the slots they can use before closing. Give any other candidate routes for those same slots as `unconfirmed`. Record the usable channel while leaving the person’s reasons private.

```json
{"slots":["phone-1","written-1","written-2"],"offers":[{"person":"A","confirmed":["phone-1"]},{"person":"B","confirmed":["phone-1"]},{"person":"C","confirmed":["written-1","written-2"]}]}
```

```json
{"status":"insufficient","shortfall":{"people":["A","B"],"slots":["phone-1"]}}
```

The desk can see which resource to change. An authorised clerk converts one writing slot to a second phone slot and keeps the other writing slot for C. Replace `written-1` in the slot list with `phone-2` and set C’s `confirmed` list to `["written-2"]`. The desk has confirmed A and B can each use `phone-1` and C can use `written-2`. While B’s use of `phone-2` is still open, give B `"unconfirmed":["phone-2"]`. The result is `unconfirmed` with the same shortfall on confirmed routes and a candidate allocation of A to `phone-1`, B to `phone-2` and C to `written-2`. `routes_to_confirm` names B’s route to the second phone slot. When the desk confirms that route and moves it into B’s `confirmed` list, the same allocation is supported and the result is `confirmed`. Each recipient still decides whether to use the offer. Record actual bookings separately.

An existing promise also uses capacity. Keep a promised slot as the only route in that recipient’s row until they agree to a change and the desk confirms it in time. To check only the remaining offers, omit that recipient and their committed slot. Leave a slot that has already been used out of the remaining inventory.

**Exact check.** Treat recipients and slots as the two sides of a bipartite graph. Try to assign one new recipient at a time. A search from that person follows allowed routes to slots and from occupied slots to their current holders. Reaching a free slot lets the desk move the earlier assignments along the path. If the search runs out of routes, every reached slot belongs to a reached person. The reached people include those holders and the extra unassigned recipient. They collectively have fewer usable slots than people. The returned group and its complete set of usable slots certify the shortfall.

Try the confirmed routes first. A full assignment covers all the offers together. If even the combined graph of confirmed and pending routes falls short, those slots cannot cover everyone. To minimise pending routes, choose a minimum-cost full matching on the combined graph, charging one per pending route and zero per confirmed route. Suppose A might use either slot. B can use slot 1 and might use slot 2. Checking A for slot 2 keeps B on a confirmed route. Promising A slot 1 leaves two routes to confirm. Each learner still decides whether to book.

Could all the listed routes work together? Two learners can each be offered early or late, one place per slot. With opposite breaks, check who is free early before assigning the slots. With a shared break, knowing its time still leaves one learner out. Arrange a second staffed place in that break. Each pending pair counts as one check. One reply may settle several routes, costs and times may differ, and several assignments can tie. What must still be whole when they choose? Which facts are needed before using the resource, and which can be learned while the work runs?

The calculation charges one for a pending assignment and zero for a confirmed one. In the larger graph it chooses a lowest-cost alternating path for each new recipient, crediting a previously counted assignment when it is displaced. With $P$ recipients, $S$ slots and $E$ supplied routes, the bounded-size-ID implementation uses $O(P^2(P+S+E)+S)$ worst-case time and $O(P+S+E)$ space. [Implementation](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/research/trace-0.6-foundations/build-reconstruction/booking_capacity.py) · [Workshop handover](#book-who-had-a-way-to-book) · [Earlier account of shared capacity](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md#L1759)

<a id="math-one-session-or-both"></a>

## One session or both?

For the [two Saturday bookings](#book-does-c-need-one-quiet-saturday-or-both), let $U_i$ mean that C has a usable quiet session on date $i$. By the end of the second Saturday, access at least once is $U_1\cup U_2$. Access on both dates is $U_1\cap U_2$. The plans, information and dates stay fixed while C’s intended use determines which event matters. The same opening decision covers both dates at the second venue.

```python
from fractions import Fraction

# Each history records usable access on the first and second Saturday.
plans = {
    "first venue": [((True, False), Fraction(1))],
    "other venue": [((True, True), Fraction(1, 2)),
                    ((False, False), Fraction(1, 2))],
}

for venue, histories in plans.items():
    once = sum(weight for access, weight in histories if any(access))
    both = sum(weight for access, weight in histories if all(access))
    print(venue, once, both)
```

The columns are the probabilities of access at least once and access on both dates, respectively.

```text
first venue 1 0
other venue 1/2 1/2
```

The calculation uses only the two named dates. Continuous access between them would need its own evidence. [Comparing complete plans for a named goal](#found-2-a-common-mathematical-setting) · [The corrected hope calculation](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/MATH-REVIEW.md#2-corrected-hope-calculations)

<a id="math-minas-copy-of-call"></a>

### Mina’s copy of Call

In this fictional sound archive the editor needs one original track for a public preview. Mina wants both tracks of her duet, *Call* and *Answer*, for a private session. A single calibration light controls the whole recovery run. The lab gives blue probability $p$ and amber probability $1-p$. The editor must choose the setting before seeing the light. Each recovered original can go to both rooms.

| Setting | Originals on blue | Originals on amber | Chance of a public track | Chance of a private pair before Mina’s offer | Chance of a private pair after her offer |
| --- | --- | --- | ---: | ---: | ---: |
| S | Call | Answer | $1$ | $0$ | $1-p$ |
| L (booked) | Call and Answer | Neither | $p$ | $p$ | $p$ |

For the last column, Mina brings a timing-matched copy of *Call*. She agrees the apprentice, Eli, can use it to mix the duet in the private room tonight. Eli accepts. Mina keeps her copy out of the public preview. With S, amber now supplies the missing *Answer*. With L, blue still supplies both originals.

Mina and the editor agree to switch if it improves the preview’s chance and keeps the private pair at least as likely. That takes $1>p$ and $1-p\geq p$, so S meets their terms exactly when $0\leq p\leq 1/2$. At even odds the preview rises from one-half to certainty. Eli still has a one-half chance of getting both parts, though a different colour now completes the pair. If the lab revises blue to three-in-five before the choice, switching would cut the private chance from three-in-five to two-in-five.

At 14:55 with even odds, start the four-minute switch and check its entry in the run log before the strict 15:00 lock. Tell Eli which tracks became available when the light is known. Whether Eli completes a mix is a later observation.

<a id="math-when-is-it-worth-checking-the-game"></a>

### When is it worth checking the game?

For a small calculation, suppose the copy has exactly one obstacle. Either the two textures are hard to tell apart or the setup line is unclear. Fixing the right one lets the next willing player finish uncoached on this copy. The first note, “I couldn’t finish”, fits both histories. The keeper has permission and time for one edit. There is an agreed fresh trial. Those are assumptions about this comparison.

Take the two causes as equally likely. In either case a short check has a one-half chance of identifying the cause in time. A clear result is reliable here. Compare changing the textures now with checking first and making the edit the answer supports. On an inconclusive return, the agreed fallback is to change the textures **if the edit slot is still held**.

| Plan for this copy | Chance of finishing on the next trial |
|---|---:|
| Change the textures now. | $1/2$ |
| Check first. Keep the edit slot for the fallback. | $1/2 + (1/2)(1/2) = 3/4$ |
| Check first. A clear answer arrives in time, but an inconclusive return costs the slot. | $1/2$ |

In the second plan a clear result lets the keeper fix whichever fault is present. On the other half of returns the texture change still works in half the cases. In the third plan only clear returns can lead to an edit. If only one check in four gives a clear result for either cause, the same three prospects are $1/2$, $5/8$ and $1/4$. Losing the slot can make asking first the worse choice.

The calculation also allows the two causes to be reported with different reliability. Let $p$ be the chance of a texture fault, and $q_T,q_R$ the chances of a clear, timely answer in the texture and rule histories. The chance of a timely correct edit on clear answers is $p q_T+(1-p)q_R$. Keeping the texture fallback adds $p(1-q_T)$. The immediate texture edit has prospect $p$. A check that routinely misses one fault can change which comparison is useful.

For a real handover like Ivo’s, those probabilities would need evidence. Ask instead what time and support the check would use, what answer would change the edit, and what can still be done if the answer comes late. If the keeper withdraws, this plan needs another willing holder. A player completing one copy gives evidence about that trial. Rae can still decide whether to try it.

<a id="math-files-and-execution"></a>

## Files and execution

The dated [short spine](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/spine.md) shares its opening with the [dated full manuscript](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.md). The [source guide](#guide-reading-the-earlier-trace-editions) gives exact reference routes, including the original typed notation and cases. The [editorial ledger](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/review-decisions.json) records the treatment of each source span. Its checker validates the identifiers and destinations. Earlier [semantic comparisons](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/SEMANTIC-REVIEW.md), [floor comparison](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/FLOOR-RECONCILIATION.md) and [experimental navigator](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/NAVIGATOR-0.6.1-exp.4.md) retain their dates and scope.

The dated [complete Markdown](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.md), [PDF](https://github.com/markgoodbody-bit/TRACE/raw/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.pdf) and [TRACE-0.6.8-examples.zip](https://github.com/markgoodbody-bit/TRACE/raw/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8-examples.zip) are available separately. The PDF also carries the examples ZIP as an attachment. Extract the ZIP into one folder and run the commands below there using Python 3.10 or later. The archive contains the finite models, their tests, the workshop inputs, `guide-booking.json` and the correction replay printed in this book. The [0.6 construction record](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/SEMANTIC-REVIEW.md) gives the context for the earlier edition checks.

```sh
python3 correction_replay.py
python3 -m unittest discover -s . -p 'test_*.py' -v
python3 simulator.py
python3 simulator.py --input scenario.example.json
python3 simulator.py --deadlines guide-booking.json
python3 simulator.py --inquiry
python3 dispatch.py
python3 choice_history.py
python3 navigator_reasons.py
python3 return_trial.py
python3 foundations/countermodels.py --output hope-replay.json
```

Open `navigator.html` locally to use the game example or enter your own situation. Choose a result, give its source, and name the next person and the terms of their work. Keep the turn before entering a new one. Download the current turn, or include earlier turns if their holders agree they can travel. Changing a reported attempt keeps the earlier observation with the attempt it describes. `return_trial.py` reproduces the game comparison. For the one-in-four variant, run `python3 return_trial.py --clear-texture 1/4 --clear-rules 1/4`.

Open `navigator-0.6.1-exp.5.html` from the extracted folder in a browser. It lets you compare two already-written histories. In one the learner’s corrected leaving time reaches the organiser soon enough to move the check. In the other the earlier slot has gone. The learner keeps the reason private in both. For numerical examples of hope, the final command reruns the finite foundation cases, including how continued support can keep a route viable across two periods. The supplied reference output is `foundations/expected.json`. For a new situation the reader supplies the people, their aims, the evidence and the possibilities to examine.

The command with `--input scenario.example.json` runs the workshop example. Its success probability is 7/8 with early observation and 3/4 after the fallback deadline. Running `simulator.py` without arguments illustrates a separate joint law, which gives 79/100 and 18/25. When supplying a law, JSON decimals retain every digit as written. Probabilities may also be entered as exact fraction strings. At equality the example makes the observation available before the choice. The separate delivery case distinguishes acknowledgement, actual delivery, backup cancellation, an inclusive due time and a strict hardening boundary. Its cancellation input represents a backup already cancelled before delivery.

<a id="math-scope-of-the-calculations"></a>

## Scope of the calculations

In the workshop calculation the list of policies contains only actions that fit the declared capacity. With one unit free and a backup that needs two, the direct route is the only choice. A success chance of zero for that choice tells the organiser they need a new route. If two entries give different capacities, return the conflicting input for correction before comparing plans.

For an actual delivery, check both its due time and the onset of the loss. A delivery already at a strict loss boundary cannot prevent that loss, even if the due time is missing. If a separate backup could still arrive in time, keep the result open. Check each available route before reporting the combined result.

The models use the inputs declared in each example. A feasible allocation depends on the listed people, slots and compatible routes. A deadline calculation depends on the named clock and the plan’s prerequisites. A forecast of two sessions needs their joint histories. A ranking can help choose what to ask next, while action still needs an answer from the person who holds the decision.

The [source guide](#guide-reading-the-earlier-trace-editions) connects the reading to the earlier notation, cases and optional technical contracts. The [mathematical synthesis](#found-mathematical-foundations) develops supported prospects, prevention, maintenance and the cost of withdrawing support. [Reader and construction records](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/SEMANTIC-REVIEW.md) identify the excerpts and assumptions behind the examples. Human field effectiveness, any advantage over ordinary prose, and a general implementation of the language remain open research questions.

<a id="found-mathematical-foundations"></a>

# Mathematical foundations

Research candidate · 16 November 2026 · foundation work toward TRACE 0.6, with 1.0 a destination.

**Purpose:** make change, harm, formation, worthwhile possibilities, correction and answerability usable across contexts. This construction integrates known mathematical tools. It does not derive ethics from probability, define felt hope, establish artificial experience or claim new mathematical theorems.

<a id="found-1-start-with-distinctions-not-a-single-score"></a>

## 1. Start with distinctions, not a single score

The proposed local account is

$$
\mathcal L_t=(E_t,V_t,C_t,F_t,N_t,P_t).
$$

This is a typed interface proposal:
- $E_t$: evidence, claims, sources, time, disagreements and correction history.
- $V_t$: affected subjects, attributed goals, burdens, representation and usable objection/refusal.
- $C_t$: self-undertakings, social promises, offers and externally grounded obligations, with their different grounds.
- $F_t$: physical implementability, information, carriers, resources and support dependencies.
- $N_t$: stated normative requirements and permission questions, including disputes.
- $P_t$: conditional prospects and comparisons between named complete plans.

Honesty constrains what the whole account may claim. Regard determines whose lives, possibilities and burdens enter it and who can challenge its framing. Responsibility connects undertakings to capacity, consequences and response. Hope concerns valued futures and the means that may be discovered, created, sustained or restored. These roles interact; multiplying four scores would hide their different meanings.

The model never infers consent from benefit, duty from cooperation, delivery from a promise, impossible from unknown, or moral standing from complexity. These are normative and epistemic boundaries supplied by ME/TRACE, not consequences of an optimizer.

<a id="found-2-a-common-mathematical-setting"></a>

## 2. A common mathematical setting

Use a finite horizon $t=0,\dots,T$, history $h_t$, an explicitly bounded participant set $I$, and declared models $m\in\mathcal M(E_t)$. Read notation locally. Here $B$ records burdens and $Q$ a protection probability. The encounter notation uses them for a working belief and a candidate function. A model supplies transition and observation laws. Compare plans only where the conditional prospects are defined for both. For evidence of zero probability, state a justified continuation or leave the comparison open. Each actor's policy uses only their available information; an evaluator's knowledge is not automatically the actor's knowledge.

Let $G_i$ be an attributed goal event over a complete trajectory, $S_i$ a protective trajectory event, and $B_i$ a typed burden vector. An instantaneous achievement and sustained provision are different events. Preserve the original goal, losses and authorship when a goal changes.

For one complete feasible plan $\pi$ and a credible predeclared alternative $\rho$,

$$
J_{i,m}(\pi)=\Pr_m^\pi(G_i\mid E_t),\qquad
Q_{i,m}(\pi)=\Pr_m^\pi(S_i\mid E_t),
$$

$$
D_{i,m}(\pi:\rho)=J_{i,m}(\pi)-J_{i,m}(\rho).
$$

Report the absolute $J,Q,B$ coordinates of both plans, plus paired differences. Use distributions or bounds for burdens where available; an expected burden alone can conceal extreme losses. Different units are not summed without a declared justified conversion.

For uncertain models, calculate each pair *inside the same model*, then report

$$
[\inf_m D_{i,m},\sup_m D_{i,m}],
\quad [\inf_m J_{i,m}(\pi),\sup_m J_{i,m}(\pi)]
$$

and corresponding baseline/protection ranges. They are model sensitivity ranges, not confidence intervals. The same information-responsive policy must be evaluated throughout. It cannot know which model is true before an actual observation distinguishes them.

A positive aspiration gain need not be desirable. In CC's counterexample, changing a plan from 0.1 attainment with otherwise secure failure to 0.3 attainment with otherwise ruin improves $J$ by 0.2 while worsening protection by 0.7. These are stipulated figures, not real-world forecasts. Separate protective outcomes expose the trade; they do not decide its legitimacy.

<a id="found-3-where-regard-enters"></a>

## 3. Where regard enters

Regard is not $w_i>0$ in a weighted sum. A tiny positive weight can still permit almost unlimited sacrifice of that participant. Goals, standing and burden-bearing remain contestable inputs.

The affected-subject record includes:
- the source of each goal and material boundary;
- benefits, losses and responsibilities of helpers as well as beneficiaries;
- representation gaps and disagreement;
- actual means to challenge the goal, model or proposed action;
- privacy, refusal, withdrawal and relevant externally grounded duties.

A comparison which improves by silently deleting a participant or replacing their goal is a different comparison. A source-preserving audit can detect some such changes; it cannot certify complete regard.

Constraints may narrow one actor's permitted opportunities while cooperation expands what people can do together. Neither effect has a universally positive probability delta. An opportunity count is not a moral value measure.

<a id="found-4-responsibility-connects-commitment-capacity-and-response"></a>

## 4. Responsibility connects commitment, capacity and response

Represent an undertaking as

$$
c=(kind,bearer,beneficiary,content,trigger,due,grounds,scope,
acceptance,support,review,succession).
$$

The source, validity, capacity and performance of this record are separate axes. A self-undertaking need not create a recipient's reliance. An externally grounded obligation need not originate in a voluntary promise. A loss of capacity does not automatically erase an obligation or establish blame.

For resources $r$, slots $t$, task allocations $x_{kt}$, capacities $b_{rt}$ and demands $a_{rk}$,

$$
\sum_k a_{rk}x_{kt}\le b_{rt}.
$$

Two separately feasible undertakings may violate this joint constraint. Unknown future support stays unresolved or belongs to a declared stochastic model. A helper's own needs and other undertakings stay in the account.

Separate:

$$
\mathcal A=\mathcal F\cap\mathcal N,
$$

physical implementability and normative acceptability. Also separate actual world sets, model-relative sets and demonstrated subsets. No demonstrated acceptable plan is not proof that no plan exists. If the original commitments cannot jointly be fulfilled, notification, support-seeking, authorised revision, substitution and repair are separate possible actions with their own authority and feasibility. Impossibility does not silently rewrite the original obligation.

<a id="found-5-a-promise-can-change-another-persons-options-before-delivery"></a>

## 5. A promise can change another person's options before delivery

An announcement $z$ may change a recipient's policy $\eta_z$. Delivered support $s$ can change actual capability. In a stipulated causal model,

$$
J(z,s)=\mathbb E[\mathbf1_G\mid do(Z=z),do(S=s)].
$$

First change the announcement while support is absent. Then change delivery while the announcement is in place.

$$
\Delta_z=J(1,0)-J(0,0),\quad
\Delta_s=J(1,1)-J(1,0),
$$

The two differences add to $J(1,1)-J(0,0)$, the total change along this path. The interaction below answers a separate question. How much does the effect of delivery change when an announcement was made? Adding it to the total above would count it twice.

$$
\Delta_{zs}=J(1,1)-J(1,0)-J(0,1)+J(0,0).
$$

This is ordinary causal finite-difference accounting under explicit assumptions. Observational conditional probabilities do not identify these effects automatically.

An assurance can cause someone to release a backup, producing a change before anything is delivered. Correcting the assurance after the backup deadline may fix the record while leaving the lost option unrepaired. The simulator must expose that timing rather than treat a correction flag as repair.

<a id="found-6-hope-includes-creating-maintaining-and-recovering-support"></a>

## 6. Hope includes creating, maintaining and recovering support

A useful support package can require several contributions jointly. In one simple model,

$$
J(z_1,z_2)=\tfrac12+\tfrac12 z_1z_2.
$$

Either contribution has zero marginal effect alone; together they create a reliable route. This can expose useful cooperation that one-at-a-time ranking misses.

The repaired hope account compares complete plans. It does not subtract a value that already includes the contemplated action:

$$
V(h)=\max_a Q(h,a)\Rightarrow Q(h,a)-V(h)\le0.
$$

Learning, construction and asking for help can already belong to the initial optimum. Explicit comparison with an actual alternative restores the meaningful question.

No equation here requires constant progress, self-sufficiency or personal control. Waiting, rest, companionship and maintenance may matter without increasing the selected success probability. An unknown route has no justified probability merely because it is conceivable; an incomplete search does not establish hopelessness.

Information and world change remain distinct. For a fixed model, terminal event $G$ and complete adaptive policy, take increasing information $\mathcal F_t\subseteq\mathcal F_{t+1}$. Then $M_t=\Pr(G\mid\mathcal F_t)$ satisfies $\mathbb E[M_{t+1}\mid\mathcal F_t]=M_t$ by the tower property. A changing display can lose evidence. If it shows a fair bit today and erases it tomorrow, a forecast based on the display alone can move from certainty to one half in either history. A downward trend in selected unresolved cases does not diagnose miscalibration: removing resolved successes alone can create that trend. Statistical use needs a declared cohort, observation/selection process and test, beyond this prototype.

<a id="hope-at-the-workshop"></a>

#### What did the person get to find out?

In [the kit-loan example](#book-what-would-renewing-the-kit-loan-preserve), the earlier estimate for a ready session with support was 60%. On today’s evidence the same plan gives 50% and letting support end gives 30%. The forecast fell 10 percentage points. Renewing support has a paired advantage of 20 percentage points today. Those numbers describe readiness in the stipulated model. The learner decides what a ready session is for. [Paired plans and named outcomes](#found-2-a-common-mathematical-setting)

In this constructed continuation, a newcomer wants a hands-on turn to discover whether they want to learn repairs. Fix their question and today’s closing time. Let $T$ mean that they actually had the turn by closing, $G$ that they had it and judged it enough to answer their question, and $B$ that they booked another repair class. Only the newcomer can say whether it answered their question.

| History through closing | $T$ | $G$ | $B$ |
| --- | --- | --- | --- |
| The keeper sets aside paid time and unlocks the tools. The newcomer fits the part, says the turn answered their question and asks to illustrate the guide. | 1 | 1 | 0 |
| The tools stay locked through closing. The newcomer leaves still wanting the turn. | 0 | 0 | 0 |

With only the next-class register, both histories fit $B=0$ and the possible values of $G$ are $\lbrace 0,1\rbrace$. Counting the two rows supplies no odds. A third possibility matters in practice. If the keeper saw the turn and the newcomer keeps their conclusion private, the keeper can establish $T=1$ while $G$ stays open to them. The newcomer owes the keeper no account of how they feel.

Carry the answer into a decision. After the missed turn, the keeper can check paid time, tools and whether another offer would reach the newcomer while they still want it. After the request to draw, ask what they want to make, who could supply the part and time, and whether they want to share the result. Keep the original question and the proposed drawing as separate aims. A booking, a completed drawing and permission to publish each require their own evidence. [Formation](#spec-constructive-formation-not-only-prevention) · [Aims after an offer changes](#book-a-choice-after-the-options-change) · [Human account, chapter 11](https://github.com/markgoodbody-bit/mechanical-ethics/blob/717479efb773d2e2e11f2ce24e3ebce03d54addb/working-editions/v1.2.8/ME-1.2.8.md#hope-at-the-workbench)

[Compare the choices each person could actually use](#new-possibilities). A new possibility may depend on support from several people. Test the whole arrangement against the same situation without it and carry the cost to each holder.

<a id="forecast-replay"></a>

#### A forecast that closes the route · r007, revised in r008

**What can the observer establish about its own part? · r008** Let H contain the histories and mechanisms compatible with the evidence, including who selected what could be observed. For the same participant and horizon, compare a specified change π with the existing arrangement ρ. Hold background conditions fixed within each pair. Let downstream responses vary. For a stated outcome g, retain the set

$$
D_g = \lbrace g(h,\pi)-g(h,\rho):h\in H\rbrace.
$$

If H is empty, revisit the premises. A single value identifies this difference within the model. Several values can still agree on a direction. If zero and a gain both fit, leave the gain open. The set carries no probability weights. Compare each person's cost and options separately. In the opening example r records whether the person would answer this particular offer. Take π to supply a usable opportunity and ρ to withhold it. Then $D_u=\lbrace 1\rbrace$. With reliable delivery, $D_y=\lbrace 0,1\rbrace$ if both responses fit after opening access. More generally $D_y=\lbrace r(h,\pi)d(h,\pi):h\in H\rbrace$. If only $(r,d)=(0,1),(1,0)$ fit, the gain in access is certain and the gain in recorded replies is zero. The comparison grants no authority to run an experiment.

**Try to break it.** Suppose the desk can lose a reply. Let d indicate successful transmission and use $y=u r d$. With $u=1$ and $y=0$, both $(r,d)=(0,1)$ and $(1,0)$ fit. Even opening access leaves the answer uncertain. A received “no” or “only if” counts as a reply. Preserve the refusal or the condition. If a prior agreement gives non-reply a particular consequence, show the agreement, its scope and the trigger separately. Look for a permitted independent receipt. If a new offer changes the aim, a later answer settles the new question only.

Fix one person, one round and a complete register. Keep reply access $u$ separate from usable booking access $u_t$ below. A pass-only channel can carry a refusal while leaving no way to book. Assume a booking requires a usable choice on the sole route. Revisit that premise for automatic, coerced or proxy entries. Write $e_t$ for the route being enabled for this person, including any continuing grant, $u_t$ for the person having a usable choice in time and $b_t$ for a booking completed in this round. Use the same event for scoring and selection. With these binary events, $b_t\le u_t\le e_t$. The score for predicting no booking splits into three terms.

$$
1-b_t=(1-e_t)+(e_t-u_t)+(u_t-b_t).
$$

A correct prediction can come from a disabled route, an enabled route the person could not use, or a usable offer with no completed booking. None alone establishes refusal. Check the actual reply, its scope and who may use it. Even a timely yes can go unprocessed. Before asking again, distinguish what was sent, what reached the desk in time and what the desk did. Check for a later change of mind. Complete a still-authorised request in time and verify it. If the desk missed it, own the miss and seek a repair within permission. If a second channel can book, total bookings need not pass through the first. Check all routes relevant to the claim. Keep every compatible row. If none fit, revisit the premises. If they disagree on access, leave access open.

Under $e_{t+1}=b_t$, a single $b_t=0$ forces all subsequent bookings to zero while the rule and sole route persist. Repetition supplies no test of what the person would choose with access. The weaker condition $e_{t+1}\le b_t$ suffices. If any past booking qualifies, the implication can fail. Look for a permitted way to change the next selection, including a different aim the person proposes.

Hold three separate places, staff time, A’s booking and B’s refusal fixed. Enabling a timely choice for C in the first round raises usable coverage from $2/3$ to $3/3$. Accuracy of the same no-booking forecast stays at $2/3$ if C passes and falls to $1/3$ if C books. C decides. Do not optimise either count in isolation.

**Whose answer depends on whose access?** The split locates a gap in each record. It cannot assign cause. Suppose instead B says “only with C”. If both now choose to book, the forecast scores 0/3. Restoring C’s route can reopen a joint possibility. B’s condition alone authorises neither booking. Check each person’s current instructions and what may be shared.

<a id="later-pass"></a>

**What does a later pass settle?** Consider two dates C may book separately. The desk withheld the only route on a forecast the first time. It restored access the second time and C replied “pass”. Assume reliable receipt, a complete register and automatic fulfilment of a yes. A pass is a reply ($y=1$) with no booking ($b=0$). Honour it. Ask for no reason. Leave the decision with C.

* **What did restoring access do?** Keep the first exclusion fixed. Compared with withholding again, restoration gave C a usable choice and changed no booking in round two.
* **What did the earlier exclusion do?** Compare offering both times with what happened. C lost the first chance. Suppose C would give the same answer twice unless exclusion turned a later yes into a pass, perhaps through making other plans. Either C would always pass or C would have booked both. Keep the changes in bookings paired within each history.

$$
D_{(b_1,b_2)}=\lbrace (0,0),(1,1)\rbrace,\qquad D_{b_1+b_2}=\lbrace 0,2\rbrace.
$$

Adding the two separate ranges would admit a lost booking on just one date. That takes another premise. Allow an independent change from yes to pass and $(1,0)$ also fits. Rule out both kinds of change and only $(0,0)$ remains. Record the missed opportunity in every case. Start the comparison at the earliest action that could have shaped the answer. Score what happened separately from what the forecast would predict under uninterrupted access. [Compare histories](#forecast-replay)

**What can memory add?** A separate model replaces the filter. Each round an offer is usable with probability $q$, independently of the person and other rounds. The person books exactly when the offer is usable and the answer is yes. The observer sees only past usability and booking. Start with even odds. The answer to the same question independently flips between rounds with probability $0\le f\le 1/2$. The flip rate $f$ is separate from the previous delivery flag $d$. Best expected accuracy on the current answer, averaged over histories of $N$ past rounds, obeys

$$
B_0=\tfrac12,\quad B_{N+1}=f+(1-2f)[q+(1-q)B_N].
$$

An offer resolves that round’s answer before the next flip. With $q=.02,f=.05$, always predicting no booking scores 99%, yet even unlimited history gives only about 57.63% on the current answer on average. A revealed answer one round ago gives 95% for that history. With $f=0$ any fixed $q>0$ eventually resolves it almost surely, while $q=0$ leaves chance. The workshop supplies neither rate. If a refusal controls the offers, an earlier exclusion shapes the answer or a trial changes the aim, reopen the assumptions.

[Return to C](#forecast-and-choice) · [Selective loop](#book-one-offer-two-outcomes) · [Missing alternatives](#math-when-one-past-menu-is-incomplete) · [Compare plans](#found-2-a-common-mathematical-setting)

<a id="found-7-recursive-refinement-make-compression-answerable"></a>

## 7. Recursive refinement: make compression answerable

Let $\alpha:X\to\bar X$ compress detailed states and $\gamma(\bar x)=\lbrace x:\alpha(x)=\bar x\rbrace$. A compressed state can certify a protective condition $S$ only when

$$
\gamma(\bar x)\subseteq S.
$$

If no detail fits the summary, reopen the premises. Having *some* safe detail state is insufficient. Total resources of two can represent $(1,1)$ or $(2,0)$; only the former meets a one-unit-per-person floor.

Abstract actions also need executable implementations using the actor's actual information, with all relevant concrete successors represented. Child guarantees must have compatible shared-resource, clock, consent and authority assumptions. Otherwise individually sound children can form an unsound parent.

This is the precise research interpretation of the fractal intuition: repeat a bounded pattern of inquiry while preserving the distinctions needed for the current claim. It is not a claim of exact self-similarity of people, institutions and minds.

A finite budget with merely positive costs does not ensure recursive termination: $1/2+1/4+\dots$ remains within one. Bound total steps or charge a supported positive minimum cost per step. A depth limit suffices for exhaustive traversal only with finite, terminating work and child generation at each node. When expansion stops early, unresolved limits propagate upward.

**Using the test with evidence.** Let $W=\lbrace u\in\gamma(\bar x):u\text{ satisfies the binding premises }E\rbrace$ and let $S$ be the states in which the claim holds. Read the result in this order.

| Compatible states | What the evidence warrants in this model |
| --- | --- |
| $W=\varnothing$ | Reopen the premises or the model. Withhold both the claim and its opposite. |
| $W\ne\varnothing$ and $W\subseteq S$ | Every admitted state supports the claim. |
| $W\ne\varnothing$ and $W\cap S=\varnothing$ | Every admitted state rules the claim out. |
| $W\cap S\ne\varnothing$ and $W\setminus S\ne\varnothing$ | Keep the claim open. Seek a distinction that could change the decision. |

Two people can give conflicting reports in one possible history. Treating both reported contents as binding facts is a further assumption. [Short AI-first working text, operational rule](https://github.com/markgoodbody-bit/TRACE/blob/367e0e565338514cec04c188c504e821c9f58e4a/working/ai-first/TRACE.md#zoom)

<a id="hold-coverage"></a>

#### Which routes did the hold cover?

This r004 example applies [FN07, refinement](#found-7-recursive-refinement-make-compression-answerable) to [the dispatch decision](#book-a-warning-before-dispatch). Fix the target, its commitment time and the person making the claim. For a feasible plan $\pi$, let $W_i^\pi$ be the finite set of joint histories compatible with the evidence available to person $i$ at the time of their decision and the stated transition model under $\pi$. For a later finding, update the evidence with what was actually done. An instruction alone leaves its execution open.

In history $h$, $R(h)$ contains the configured routes for this dispatch, including fallbacks enabled by the plan. Use a stated inventory of complete ways to issue the notice. Count an idle route too. A hold on a necessary shared step can cover several routes. Set $b_h(r)=1$ when an authorised hold took effect on route $r$ strictly before commitment and still governed it at commitment, and $b_h(r)=0$ otherwise. The smallest and largest counts of uncovered routes give the bounds.

$$
u(h)=\sum_{r\in R(h)}(1-b_h(r)),\qquad
[L,U]=\left[\min_{h\in W_i^\pi}u(h),\ \max_{h\in W_i^\pi}u(h)\right].
$$

If the set of histories is empty, reopen the premises. Otherwise $U=0$ warrants coverage within the stated scope, $L>0$ establishes a gap, and $L=0<U$ leaves full coverage open. Support the scope with a current route inventory or evidence that every admissible route passes through an effective common gate. If an unlisted route could change the answer, carry it as a possibility or leave the wider claim open. A complete inventory with no route warrants “no route configured”. Route counts depend on how the inventory is divided. Crediting a hold with preventing a dispatch also needs a supported account of what would have happened without it ([FN05](#found-5-a-promise-can-change-another-persons-options-before-delivery)).

**At 10:30.** In this variation, the North Hall notice has a primary route and at most one fallback. The primary hold is verified before 10:30 and through dispatch. Times share a clock. A hold first effective at 10:30 misses the strict boundary. A hold lifted by dispatch needs evidence of a timely reinstatement.

| What the operator can establish about North | Uncovered routes $[L,U]$ |
| --- | --- |
| The primary record alone, including ten copies of it | $[0,1]$ |
| The primary record and an independent observation that nothing was sent | $[0,1]$ because a free fallback could have stayed idle |
| The fallback existed and was free at dispatch | $[1,1]$ |
| The inventory excludes a fallback, or its timely hold is verified through dispatch | $[0,0]$ |

Before dispatch, ask the duty operator which routes can send North and which hold governs each. At dispatch, verify what was in effect. South has its own authorised route and staff in this example. Tell its team they can proceed. If a proposed common stop would take South down too, carry that loss into the choice.

**Can the sender choose a working action in time?** Suppose just one of stewards A and B can hold all North routes. On either rota a request to the duty steward will take effect in time. The sender can make only one request, with no time for forwarding. Until they learn the rota, the two histories look identical. Let $C(h,a)$ be one if request $a$ secures the hold on rota $h$, and zero otherwise. For columns “ask A, ask B”, the success rows are $(1,0)$ on rota A and $(0,1)$ on rota B. The order of the choices matters.

$$
\min_h\max_a C(h,a)=1,\qquad \max_a\min_h C(h,a)=0 .
$$

A suitable steward exists on each rota. With the same information in both, neither fixed request guarantees a hold. A verified rota arriving before the last useful request makes “ask the duty steward” one feasible policy in both histories. The same answer arriving afterwards is useful for review. Counting the two histories supplies no odds.

**What can a private register establish?** Suppose five workers could each have filed one report about the same suspected fault by Friday. Any subset could have filed privately. Zero public entries fits every count from zero to five. Without an evidenced limit on the cohort or number of reports, silence alone gives no finite upper bound. A permitted, checked count of five distinct reports establishes that count for its authorised receiver. The equipment's condition and the next worker's protection each need their own evidence. If combining details could identify a worker, the supervisor can seek an independent equipment check before the next use. The workers retain their choice about disclosure. [Custody and correction](#book-what-could-c-do-with-that-notice) · [Finite replay](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/hold_coverage.py)

#### What stays possible after we act?

<a id="keeping-the-choice"></a>

**Which futures does this move close?** Work locally, at the last useful decision. Separate a refusal, an accepted undertaking and a possibility someone might welcome. Check who can change each. A benefit gives no permission. A preference alone creates no undertaking.

~~~text
E       situations still consistent with this actor’s evidence
π       one plan, same next act wherever timely observations agree
Yₕ(π)   possible histories through the deadline under π in situation h
X(y)    exclusions breached in history y
L(y)    undertakings left unmet in y, including any required whole offer

include waiting, doing nothing and joint moves where possible
for each π
    for each h in E
        trace defaults, π, other actors, fallbacks and clocks
        keep π in Kₕ if feasible, authorised and every y in Yₕ(π) has X(y) = L(y) = ∅
K = ⋂ₕ∈E Kₕ        plans that meet both tests on the information available
~~~

Require nonempty E and nonempty successors for each feasible plan. Keep a proved plan when a different plan is unresolved. Report a lower bound on the choices. A missing route or shared dependency that could invalidate the proof reopens that claim. Conclude that K is empty only after covering the stated search. Then show the collision. Can a timely observation separate the cases? Can willing people create a route? Protect what can still be protected within authority and name any remaining loss, its bearer and who can repair it. Where several plans fit, show whose usable options each creates or loses and at whose cost. Return to the chooser.

**Jo’s directions.** Web and print go out automatically to different groups. Jo asks the desk to keep a photograph private and send directions to every group reachable without it. The desk agrees. Both files are checked, independently cancellable and the only routes. Let P contain the editions with the photo and C the cancellations. Exposure is P ∖ C. Lost safe editions are C ∖ P. Both vanish exactly when C = P. Move the photo from print to web and the cancellation must move too. If both editions instead wait for approval, approve the complement of P. Check the release log before reporting what went out. If the desk instead promised all groups directions, a cancelled route leaves delivery due. Check for another permitted route.

<a id="default-switches"></a>

**Derive the control from its effect.** Fix independently switchable outlets $U$ before commitment. The desk has agreed to deliver on each clear outlet, the photo is the only exclusion and there is no editing or alternative route. Let $R_0$ be the default releases, $G=U\setminus P$ the required releases and $T$ the outlets whose state is flipped. With symmetric difference $\triangle$,

$$
R=R_0\triangle T,\quad X=R\cap P,\quad L=G\setminus R,\quad
T^{\ast}=R_0\triangle G.
$$

The two errors are disjoint and $X\cup L=R\triangle G=T\triangle T^{\ast}$. Thus the unique exact change set is $T^{\ast}$. An automatically publishing outlet needs cancellation only when it carries the photo. An outlet that waits needs approval only when clear. Either can be left alone when its default is right.

This identity relies on independent, reliable flips and a complete target. With a shared control, check whether any available act produces $G$. If some releases are optional or several combinations suffice, test membership in the acceptable family instead. An already published photo is part of the history. A later withdrawal can limit further exposure.

<a id="actual-switch"></a>

**Which switch moved? · r019.** At 14:58 the 15:00 default is release for both outlets. Only web carries the photo. Print is due. Someone has already flipped one switch. An 80-column table ends “Target flip = web | Actual …”. Even a perfect copy of the target leaves two incompatible corrections. If web was flipped, leave both alone. If print was flipped, flip both. No fixed set of further flips works in both histories.

The desk has independent switches, time and authority to recover the full line, correct and verify before release. Wrap the original uncut fields or read the actual controls. Wrapping a clipped copy cannot restore it. Check for queued changes. Verify web off and print on at release. If the desk has to hold both to protect the photo, it still owes print. [Check the copy](#travelling-copy) · [Replay the two histories](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/holders_r019.py)

<a id="false-ticket"></a>

**What does the receiving desk do with “False”? · r020.** Bea chose a blue test swatch. She keeps it. Dyeing her scarf requires a separate current yes verified by Kit by 16:20:00 inclusive. Kit controls the bath, has agreed to this rule and can stop the automatic start before it acts. A tick appears. Bea says “I only said yes to the sample.” Stop the start and check the actual instruction privately with Kit.

> The sample is yours. Your yes covered that alone. I’ll check the scarf instruction with Kit now. Without a separate yes verified by 16:20, you can collect the scarf undyed.

Two imported tickets both display “False”. One holds a Boolean false. The other holds five characters. In the tested Windows path a check for truth treated the nonempty text as a yes. The same words produced opposite acts. Test true, false, pending and blank on the receiving system. For these formats only a typed true in JSON or the exact agreed CSV text `True` can pass the first check. Check the person, object, authority, latest instruction and time independently of the token. Keep the scarf out on a no. With an unresolved record, keep it out and check while there is time. Preserve today’s chance for a timely yes. Once the bath closes, that chance is gone. Verify what actually happened. [Original scarf comparison](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/arrival_r020.py) · [Follow the same input into a repair](#checked-inputs)

<a id="checked-inputs"></a>

**Who checked the instruction to put it right?** Suppose the printer sees the circle on the wrong side. The instruction about moving the packets arrives as the word `False`. A program that treats any nonempty word as true would swap them. At the booking desk the same mistake could tell Mina her place was confirmed. Check the meaning of each field where somebody acts on it, including during a correction. A reliable copy can carry a refusal.

In these examples a known format tells the receiver how to read the field. It takes separate evidence to establish who gave permission, for what and whether it still holds. If the printer lacks permission, keep the packets sealed and refer the routing to the desk. If a booking receipt is unclear, check the current record before trying again. A blank alone cannot settle that question. If a complete current log proves no earlier request and no receipt can apply, use that evidence to make the authorised first attempt if it can still take effect in time. A known instruction to send news still calls for the notice. Keep the evidence of sending separate. A check can be the right next act both when the desk knows it sent the request and when it cannot say whether it did.

**What else moved when you put it right?** A reader that keeps only the last of two answers can make a disputed ticket look clean. Check for repeated fields before that information disappears. In the booking example a repeated negative alone proves nothing. If all supplied fields are checked negatives and the independent log already proves a clean start, the repetition need not cost the last second. Keep conflicting or unresolved duplicates open for checking. If the desk knows it made one request and the receipt alone repeats, keep the request on the account. At expiry check whether the person used the place or the hold expired. A verified current refusal settles the choice. If a stale no blocks an authorised yes, keep the item out while the desk repairs and rechecks the ticket in time. Treat an inapplicable ticket as unresolved in the example. A clean ticket alone cannot establish authority.

Removing a recorded introduction can bring a private rehearsal onto the live channel. Delaying the speakers can play the rehearsal later. Check which part of the room sound will reach the courtyard, and keep the agreed live minute if the controls allow it.

The original r020 scripts use checked true or false values for these steps. The extra transfer above changes that assumption. The companion example `examples/arrival_v060.py` checks the values at the receiving steps and keeps an explicit comparison with the earlier mistake.

<a id="effect-comparison"></a>

**How far may we compress?** With a timely, authorised, costless observation $s=\alpha(h)$ and unchanged controls, the summary suffices for this guarantee exactly when

$$
\forall s\in\alpha(E),\quad \bigcap_{h\in E:\alpha(h)=s} K_h\ne\varnothing .
$$

Identical summaries require a shared plan. Test the whole cell, since pairs can all overlap while the intersection is empty. Conversely choose a common plan per cell. Each person who has to act must still be able to implement that plan from what reaches them in time. If asking changes time, consent, burdens or other effects, put the inquiry inside π. For Jo, “one photo” merges two opposite acts. The four file configurations require four different cancellations, hence at least two bits in a fixed-length summary if the summary alone guides the act. Privacy alone needs zero digits. A common stop can prevent all disclosure, yet no observation can make that switch release just one file.

<a id="message-in-time"></a>

#### What has to reach the next person?

**What must get through in time? · r009** Two players want the option of a duet. They authorise the tutor to prepare any suitable room. Both keep their solo turns and can still pass. The caretaker knows which one of A, B and C is closed. The tutor cannot check. They may share room information. The tutor can prepare just one room. Each open room takes two minutes. A spare room D takes four and is always available. Finish strictly before minute six. These times include getting the invitation to both players.

Suppose the agreed start is minute two. The caretaker could report which room is closed. There are three possible answers. Their reliable channel takes one minute per bit, with fixed message length and no other signals. Two bits leave two minutes. Finishing at six misses the opportunity.

Instead, they agree in advance that 0 means “prepare A” and 1 means “prepare B”. Send 1 if A is closed, 0 otherwise. At minute three the tutor knows enough. The players get the offer at five. The tutor still cannot say which of B and C is closed after a 0.

| Closed | Permitted quick rooms | Send | Prepare |
| --- | --- | --- | --- |
| A | B, C | 1 | B |
| B | A, C | 0 | A |
| C | A, B | 0 | A |

**What changes the answer?** Starting at minute one, the tutor can prepare D under the standing permission without a message. At minute two no single room works throughout, so one bit is necessary. Starting at three even one bit arrives too late. A verified extension to include minute six restores that route. If the caretaker cannot tell any of the closures apart, the one-bit plan fails even at minute two. Seek another source or a later turn. Keep the solo turns and tell the players what remains possible.

**Whose choice did we compress?** Change the promise. The players want to choose between the two open rooms themselves. Sending the exact pair takes the tutor two minutes after the caretaker’s message. The three pairs now call for three different offers. No one-bit code suffices. Starting at two loses the guarantee. Starting one minute earlier restores it. Ask about timing or another authorised route while the choice is still open. Choosing a room for them would silently change the task.

**Finite calculation.** Take the [plans that keep the choice](#keeping-the-choice). Fix a common start $s$, a reliable channel costing $t$ per bit and a fixed-length code agreed beforehand. The receiver waits for the whole word and has no further observation before choosing a plan. The sender can distinguish only cells $g$ of a partition $G$ of the nonempty set of possible histories. Assume finite sets, permission for the code and its implications, and that delay can only remove plans. No timing signals or partial actions are available. Include any common preparation time in $s$.

For a plan $p$, let $C_p(q)$ contain each cell where $p$ begun at time $q$ works in **every** history in that cell, including authority, costs, deadlines and remaining duties. With one strict deadline $T$ and duration $d(h,p)$ the clock test is $q+d(h,p)<T$. Cover the sender’s cells.

$$
m(q)=\min_D\left\lbrace |D|:\bigcup_{p\in D} C_p(q)=G\right\rbrace,\qquad
b_{\ast} = \min\lbrace b\in\mathbb{N}_0:m(s+tb)\le 2^b\rbrace.
$$

Here $D$ ranges over sets of plans, $m$ counts distinct instructions and $b_{\ast}$ counts bits. Treat an empty minimum as infinity. It gives no guaranteed route under these assumptions. Each possible word selects one plan, so those plans must cover every cell. Conversely assign a distinct word to each plan in a cover and send the first that works for the observed cell. At most one plan per cell is needed. Once there are enough words for all cells, extra delay cannot rescue a failure.

A zero-bit plan requires an agreed start and a common plan. A dropped message grants no permission. A short code can disclose a fact, as 1 does here. Test disclosure separately. If a reply can change, another route opens, or someone can act during transmission, [rebuild the joint plan](#new-possibilities). Verify delivery and ask each player what they now want. [Run the example](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/message_in_time.py)

<a id="short-word"></a>

**Give the slow job the short message · r018.** Change the fixed-length assumption. A technician knows which of three actions is needed. Each is the only permitted solution in its case. Start at zero. One binary digit takes one minute. Delivery is reliable. Finish strictly before six. Action A takes four minutes, B three, C one. Agree the code beforehand. The receiver starts on a complete word. No word is the beginning of another. Sending the word and revealing its length are permitted.

One digit cannot distinguish all three. Two each loses A. Send 0 for A, 10 for B and 11 for C. The finishes are 5, 5 and 3. After a 0 the receiver can start at once. After a 1 the receiver waits for the next digit. When actions are optional, choose the cover and lengths together. Giving the slowest available action the shortest word can waste the only short word on a job nobody needs. Silence carries no instruction. If all must wait until minute two, A misses again.

For the finite model above let $C(p,\ell)=C_p(s+t\ell)$. Select plan and length pairs covering every sender cell. A binary prefix code can do this exactly when such a cover exists with

$$
\sum_{(p,\ell)\ \mathrm{selected}} 2^{-\ell} \le 1 .
$$

At the longest length $L$, each word reserves $2^{L-\ell}$ of the $2^L$ leaves. Reservations cannot overlap. Conversely allocate shortest words first. Earlier words occupy whole blocks at each later depth, so the bound leaves enough free blocks. Choose an agreed covering word for each cell. Under monotone delay a repeated plan needs only its shortest word. With one length $b$ we recover the fixed-length bound. An empty word is possible only as the sole instruction agreed at the common start.

This assumes free redesign of the code and no other effects of the words or their timing. If a short word tells a bystander which person is being helped, recheck disclosure. If a reader must wait, if a digit can vanish or if actions can start during a word, rebuild the timing and [what reaches the receiver](#received-choice). [Replay the message length test](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/messages_r018.py) · [Assumptions and further tests](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/r018-notes.md)

<a id="visible-time"></a>

**Who can tell from the minute we save? · r019.** A bystander sees only when the message ends. Same start and rate, one agreed word per case. To keep two cases indistinguishable to that observer, their lengths must match. With the three jobs above the only feasible length triples are $(1,2,2),(1,2,3),(1,2,4)$. All reveal whether the job was A to a watcher who knows the schedule. Identifying a person also requires a link to that person. Only the first keeps B and C together. Finish before seven instead and two digits each work.

Group the sender cases that must look alike, joining overlapping groups. Give each group one length. Collect **all** cases assigned length $\ell$ in $U_\ell$. Let $m(U_\ell,s+t\ell)$ be the fewest permitted plans covering them at that start time, infinite if impossible. Under the preceding prefix assumptions with this one extra restriction, some assignment must satisfy

$$
\sum_{\ell: U_\ell\ne\varnothing} m(U_\ell,s+t\ell)\cdot 2^{-\ell}\le 1 .
$$

For each length in use, multiply its minimum count by two raised to minus that length. Add these products. The total must be at most one. This also suffices by the same shortest-first allocation. Groups sharing a length may reuse a word for the same plan. Counting separately can reject a working schedule. Dropping a longer word for a repeated plan can break an agreed timing match.

**Keep the early start.** Change what is visible. A room really is reserved for two minutes in every case. The public board shows only the reservation. A separate worker receives the private instruction and can begin unseen at minute one or two. Work can continue privately after the reservation ends without using that room. Finishes are still 5, 5 and 3. The reservation costs the whole two minutes. If the worker must staff the desk until minute two, A finishes at six and misses. If a bystander sees the first movement, the difference shows again. In a separate case with no room constraint, if only job completion is visible, lengths $(1,2,4)$ instead give three finishes at five. This costs the last job two more minutes before it starts. Check who can agree to wait and who else needs the room. [Replay the early start and visible finish](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/timing_r019.py) · [Assumptions and counts](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/r019-notes.md)

<a id="combined-view"></a>

**What can one person see together? · r020.** With lengths $(1,2,2)$ and finishes $(5,5,3)$, a watcher of the message end cannot distinguish B from C. A watcher of the finish cannot distinguish A from B. One person who sees both gets $(1,5),(2,5),(2,3)$. All three jobs separate. Test each promised match against everything that observer can combine, including earlier knowledge. With fixed observations, equal values on every component for the same pair give equal joint readings. Distinct audiences need separate tests. Recheck if they share results.

**Can we keep the earlier start when the worker becomes visible?** Suppose the instruction stays private, the room hides activity until minute $H$, work thereafter looks identical, and service happens visibly at completion. The worker may wait privately before starting and works continuously. With the same three jobs and permission to wait, start at 1, 2 and 4. All finish at 5. With the room booked from 0 up to 4 the worker first appears at 4 in every case. End the booking at 3 and A and B are visibly working while C has yet to start. The faster case waits two minutes and the room is unavailable for two extra minutes. Who loses its use? Whose permission covers the wait? An earlier visible finish can also disclose something about someone else. Check any duties to them without assuming permission to contact them.

If all later work stays private, the public reservation can stay at two. Change only C’s deadline to strictly before minute 4. C can finish at 3. A cannot finish before 5. Even with the room all day, they cannot finish at the same visible time and meet both deadlines. If the people agree and the work and handovers can stay private in all three cases, keep the public reservation identical. Hand over at 5 for A or B and at 3 for C. Check exits, receipts and any later signals the observer could see before promising privacy. [Room bound and limits](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/editions/0.6.8/r020-notes.md) · [Replay the combined observations](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/visibility_r020.py)

**Try the same question after a copy moves.** Two contributors still want their accessible caption on the catalogue and its authorised mirror. One replaces their public name with an agreed pseudonym. “Permission changed” could also mean removal of the caption. Those instructions need different actions. Keep the caption, update the local credit and ask the mirror to do the same without repeating the old name publicly. A receipt confirms delivery. Check the displayed credit separately on each copy. Further reuse remains unapproved. [Trace the return](#spec-correction-and-hardening)

<a id="last-change"></a>

**Which stand goes on the van? · r017.** Keep one musician’s adapted stand at the desk. Load the other on the 11:59 van. The claim codes R7B and R7b differ. The receiving directory treats the two names as one. Write HOLD and check it. Write VAN and check it. Both checks pass. The loader now reads VAN twice. Reverse the writes and neither goes. A reread cannot recover the lost choice.

Keep distinct codes distinct through storage and retrieval. Prevent silent replacement. After the last write, verify both at the loading desk against the authorised instructions while repair is possible. If blocked, protect the disputed item and keep each unresolved request open. Do what can still proceed independently.

**What would the observer see?** Mae declines a spoken explanation. The co-op still owes her a large-print key privately by 11:59. A special trip at 11:54 identifies her correction. The mixed round at 11:58 still works. Change one fact. The same 11:54 round runs anyway, with identical visible stops and handling. Use it if private delivery and notice take one minute and the proof desk at 11:56 is reachable. Mae decides whether to use it. Check who can see the notice or the subsequent visit. Delivery alone cannot establish reading.

[Check what reaches the receiver](#received-choice) · [Test what changes](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/handover_r017.py) · [Who can still act?](#after-a-no)

<a id="received-choice"></a>

**One letter reaches the tutor · r010.** Keep the [rehearsal](#message-in-time) and the start at minute two. Replace the bit channel. The caretaker can send one of three cards, AB, AC or BC. At minute three a relay delivers just one letter from the card. Either can arrive. Nothing reveals its position.

Any two cards share a letter. No choice of two cards guarantees that the tutor can distinguish yes from no in one use. Yet the caretaker can send the card naming both open rooms. Prepare the room whose letter arrives. Either way the players get the offer at five. They can still decline.

If the players want to choose between both rooms, a single letter leaves two possible pairs. No alternative assignment works because even two cards can be confused. Arrange a different route in time. If every card can also arrive blank, all three closures fit the blank. Even the delegated promise fails at this start. Keep the solo turns.

**Test the received message.** Fix a finite nonempty set of histories $E$, a common decision time $q$ and one permitted transmission with no other signal. Both sides agree the rules before starting. The sender sees $o(h)$ and uses an agreed rule $f$. Each word $w$ can produce any reading in the nonempty set $R(w)$. Include silence at the cutoff if possible. Let $K_h(q)$ contain the permitted plans that still meet the promise after the check and its costs. For a given rule, take

$$
H_y(f)=\lbrace h\in E:y\in R(f(o(h)))\rbrace.
$$

A guarantee exists exactly when there is an allowed $f$ such that

$$
\forall y\text{ with }H_y(f)\ne\varnothing,\qquad
\bigcap_{h\in H_y(f)} K_h(q)\ne\varnothing .
$$

The receiver must take the same plan for the same reading. This test assumes the receiver can implement that plan. Under that condition agree on one plan from each nonempty intersection. For joint use, require one consistent local rule for each participant across all readings they cannot distinguish in time. A bit known to one person may be unavailable to the other. Check the entire set of origins, including possible corruption. This assumes the word and its delivery have no further effects on eligibility. If they consume different resources, disclose private information or change someone’s answer, [model those events too](#keeping-the-choice). [Run the examples](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/what_arrives.py)

<a id="one-call"></a>

#### When two desks share one promise

**Two desks, one call · r011.** Noor wants to join a reading by phone. Noor asks two desks for exactly one call between them at 15:00. Even an unanswered attempt counts. Noor can decline when it rings. Send the agreed text either way. Assume those instructions stand. Here one command on a working phone causes one attempt, with retries off. A desk with a dead phone stands down. A separate service owes Noor the text.

At 14:59 at least one phone works. Each desk knows that and can check its own phone only. Phones stay as they are. Each desk needs 30 seconds to set up, with no chance to observe the other’s move or interrupt a second call. They can agree a rule beforehand but have no other signal.

| Phones working | Who could call? | What each desk can tell |
| --- | --- | --- |
| A alone | A | A sees the same as when both work. |
| Both | A or B | Each sees a working phone. |
| B alone | B | B sees the same as when both work. |

A must call when only A works. So A must also call when both work. The same reasoning forces B to call then too. Any two rows admit a plan. All three together defeat every pair of local rules. Looking at both screens together hides the collision.

**Make the turn transferable.** Suppose both desks can use a separate, reliable link. They may disclose who takes this turn and what that implies about the phones. Agree that A calls if ready and otherwise sends B a verified transfer for this reading. B calls only with that transfer and a working phone. B must finish verifying the transfer by 14:59:30, before setup starts. Verification comes first on the same tick. At 14:59:31 it is too late.

If a transfer can be lost, B can no longer infer from silence that A is calling. Keep the one-attempt limit. If reliable transfer is doubtful, arrange another permitted route before promising the call. For example, both desks could request the same job from one operator who can make the call and will act once on the first timely request, ignoring duplicates. Merging records after two calls cannot protect Noor. Check the attempt, whether Noor joined and delivery of the text separately.

**Two-person test.** Fix a finite nonempty set of histories. Each person must act or stand down once on their own timely evidence. Standing down is always possible. Let $P_h$ contain the people who could each fulfil the whole undertaking alone in history $h$. Success requires exactly one person to act, and that person must belong to $P_h$. Here an ineligible person acting defeats the promise. If an extra command can be harmless or one command can trigger retries, [check what the commands do](#what-counts).

Fix one permitted way of checking first. Use the timely evidence and eligibility it actually gives each person. If the order can vary beyond their control, include every possible order as a separate history. Give a person the order as evidence only if they can tell it in time.

Join two histories if **either** person sees the same thing in both. For every connected component $C$ require

$$
\bigcap_{h\in C}P_h\ne\varnothing .
$$

This is necessary and sufficient for those views and eligible sets. Along a link the person with the same view must do the same thing. Exactly one act fixes the other person’s move too. So the same person acts throughout the component. Conversely, agree on one eligible person per component. Each local view occurs in just one component, so each person can follow that rule.

If the desks can agree how to check, they need one feasible arrangement that works across all its histories. Choosing a different order in each history requires a way to tell when to choose it. For checks that depend on earlier findings, test [whole plans](#keeping-the-choice).

<a id="check-order"></a>

**What does my check change for you?** Suppose B may also read a lamp on A’s line. Both desks have agreed to the checks and the information they reveal. A lifts the handset to test for a tone. B checks its own phone independently and reads the lamp once. Both finish checking by 14:59:30 before setup starts, even allowing for clock error. The checks leave the lines free for setup. Here B can read just before or during the lift.

| What B’s lamp does | Read before A lifts | Read during A’s check | Either order, unknown to B |
| --- | --- | --- | --- |
| Shows whether A works until A lifts, then always shows busy | One call guaranteed | No guarantee | No guarantee |
| Lights only while A lifts a working handset | No guarantee | One call guaranteed | No guarantee |
| Shows whether A works throughout | One call guaranteed | One call guaranteed | One call guaranteed |

In each successful case A calls if its phone works. B calls only if its own phone works and the reading tells B that A’s phone is dead. On the first panel A can erase the distinction B needs. On the second A creates it.

For a strict “before”, suppose each clock can be up to one second out in either direction. Allow three whole seconds between B finishing the reading and A starting the lift. Two could leave them tied. For “during”, check both ends of the interval. If lifting A’s handset blocks B through setup even when A’s phone is dead, no lamp can rescue the B-only case.

Now suppose a lit lamp means “working” before the lift and “dead” during it. Either known order works. If B’s phone works and B cannot tell which meaning applies, the same light can mean “A will call” or “only B can call”. B needs to know **the phase when the lamp was sampled**. Had A already lifted? A later message that A has now lifted can be true in both histories. A reliable, permitted signal tied to that reading resolves the ambiguity if it arrives before setup. If the display is delayed, a time on the display may describe delivery alone. Without the distinction, secure another route before promising one call. Send the agreed text either way. Noor still decides whether to join. Try the orders in `examples/check_order_v060.py`. Give the two controls checked Boolean values. A text value such as `False` cannot tell us what B knew.

**Try three desks.** Exactly one phone works. Each desk calls if its phone works. Any two histories look the same to the third desk, yet the caller can change. For more people, other ways to share the work or later decisions, return to [whole plans](#keeping-the-choice). [Replay the earlier fixed observations](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/one_call.py)

<a id="last-light"></a>

**The last light · r017.** A storm erases two choirs’ only recordings at 10. Both request private rescue. One operator has one uninterrupted four-minute attempt. A ferry secures either original. The right relay channel saves both. The wrong one saves neither. A free check starts at zero. A reliable answer at 6 comes first on a tie. It may arrive at 7 or never. Completion at 10 counts.

At 6, relay on a verified channel. On silence, use the ferry if the agreed aim is to guarantee one and a valid allocation is in hand. Seek the rule in time. The clock cannot choose a choir. Waiting to 7 can lose both. East and West each have a winning setting. Silence makes them indistinguishable. No single setting guarantees both. If the relay is broken, somebody must lose an original. Either could still be saved. Who closed an earlier route? What can each choir still decide and what do we owe them?

For each plausible history w, there may be a policy p that works. To promise success we need one permitted p that works across w, giving the same command on the same available history. Count preparation already under way. If different commands are required, what lets each actor choose in time? If two identical requests are allowed, a service can honour just the designated one even if the senders cannot tell their roles apart. If only one request is allowed, merging the effects is too late.

[Change the equipment before the answer](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/LAST-LIGHT-r017.md) · [Try two simultaneous warnings](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/TEAM-r017.md) · [Plans](#keeping-the-choice) · [Challenge the inference](#found-7-recursive-refinement-make-compression-answerable)

<a id="what-counts"></a>

**What does the command do? · r012.** A job counter says one. The phone retries when nobody answers. One job can produce two attempts when Noor allowed one. If a desk may have to use that phone alone, settle the retry setting before making the promise. A prompt to dial on a dead phone might count, leak information, block the line or do nothing. Which applies?

Suppose exactly one phone works, neither desk can tell which, and trying a dead phone is permitted and has no effect. Both desks can press once. Noor gets exactly one attempt. Forbid the dead try and there is no such guarantee. Allow both phones to work and the two presses can reach Noor twice. In the original three rows above the impossibility survives either convention.

**Two people, concrete commands.** Write $x_h,y_h$ for their timely views at one final decision in situation $h$. List possible commands, including standing down. Keep a pair in $R_h$ only if it is permitted, possible and all its relevant effects meet the agreed terms. An unverified effect leaves a gap. For these fixed views and complete rows the test is

$$
\exists f,g\quad\forall h\quad (f(x_h),g(y_h))\in R_h .
$$

Use the same command every time one person has the same view. Try a permitted pair, carry both assignments into the remaining rows and go back on conflict. A full assignment gives instructions each person can follow. Exhaustion rules them out for these rows because each possible pair consistent with earlier assignments was tried. The [two-person shortcut](#one-call) applies when the only acceptable pairs are one eligible actor doing the one specified act and the other standing down.

**One print, two makers.** Each may correct a setting (0 or 1) or stop (X) through 15:59:30. A sees the left setting, B the right. Either can enter both once. Any X forbids printing. Knowing the other is ready leaves two settings possible. With a press that already binds both final settings and accepts a single release command, a reliable ready-or-stop signal to A suffices. Check which machine is there.

On the manual press A gets the exact verified right setting at 15:59:40. Verification precedes entry on a tie. A enters both digits once if both are present. B stands down. At 20 seconds per job, completion by 16:00:00 works. For 15:59:59, arrange verification by 15:59:39 while keeping both correction windows. If neither is possible, say so before promising. Hold on a missing check. Ask what else the makers would value. Verify both settings and both separately owed private proofs by 16:05, even if the print stops.

<a id="sealed-cards"></a>

#### From the press to the right person

**Both poems match. Who gets the cards? · r020.** Two makers have ordered photo postcards. They have already chosen the matching poem on the back if verified, blank backs otherwise. Neither accepts a guess. The organiser has gone. The desk has verified a paid two-person service with a reliable front-only route. It knows the accepted terms but cannot see the trays.

> Your photos go ahead. If the printers can check both sides in time, your poem goes on the back. Otherwise the backs stay blank. You’ve already told us what you want. You don’t need to reply again.

Only Jo and Vic may use the existing private job marks. Jo sets the photos, Vic the poems. Each sees only their own reversible tray, in final card positions. They have agreed to put the circle on the left and the square on the right. Those are the makers’ fixed collection pockets too. Each needs 30 paid seconds from seeing the marks through checking and latching. Jo is ready by 11:58. At 11:59:00 the machine takes settings completed on that tick, then prints and sorts in 60 seconds. Both latches are needed for backs. The reliable route delivers photo fronts to the correct pockets even if backs are off. If Vic sees the marks at 11:58:30, latch. At 11:58:31 leave the backs off. Same desk promise, different act. A later change of instruction still matters wherever it can take effect.

For either tray, each starting order can be kept or swapped. Of sixteen pairs of local rules, two match fronts and backs for all four joint orders. Only one routes both sets to the right pockets. The other exchanges them every time. Even the right settings fail if a chute reverses both outputs. The check must follow the last movement.

**Repair while sealed.** If routing is uncertain, keep the packets closed. If exactly one correctly paired packet of each kind is present, the outside marks are trustworthy and a printer has time and authority to redirect them, seeing which pocket holds the circle settles both destinations. If a packet might be missing, duplicated or mismatched, reopen the check. Verify private receipt. The desk owes an explanation and any agreed repair for a missed service. The marks still link work to people. The makers need supply no extra names. A mistake after exposure can leave a disclosure to address even after redelivery. [Original tray rules](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/arrival_r020.py) · [Check the printer’s permission](#checked-inputs) · [Check the last change](#last-change)

**A changed instruction.** Move a single opening chord from L to R. Tell only R and both may play. Tell only L and neither may play. With neither told, L can play after withdrawal. Check the old instruction has stopped and the new one works before relying on the switch. Ask before trading a promise for a chance.

**Who can tell?** If a partner knows that only one other person can withdraw and only withdrawal cancels the job, a nameless cancellation identifies who withdrew. Their reason may still be private. Compare what the partner can infer across histories under this rule before promising secrecy. Release the partner promptly. Keep independent duties in view. If a plan changes the views, the inference, the people involved or later turns, check [whole plans](#keeping-the-choice). [Run these finite examples](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/what_counts.py)

**Who is missing from the comparison?** Four people had a claim to a return call. One missed out. Repair the route or drop that person from the report and both new reports can show zero failures. Reconcile the original four against actual calls before reporting improvement. If the person is present on one path only, report that separately. A personal harm difference needs two comparable observations or supported estimates for that person. For each harm, ΔH is harm under the plan minus harm under the comparison, in the same units over the same horizon. A missing observation supplies no zero. Check changes to other people and events in their own right.

<a id="new-possibilities"></a>

#### Making something possible together

[Try a first duet](#first-duet) · [Can a hold cost someone a turn?](#a-bench-today)

**What could we make possible together?** For person $i$ at the relevant choice, $O_i(y)$ contains their usable options in history $y$, with support, terms and a means to choose on their information. Include joint options explicitly. For feasible, permitted plans respecting the exclusions, compare

$$
O_i^-(\pi)=\bigcap_{h\in E}\ \bigcap_{y\in Y_h(\pi)} O_i(y),\qquad
O_i^+(\pi)=\bigcup_{h\in E}\ \bigcup_{y\in Y_h(\pi)} O_i(y).
$$

Read the menu at the point of choice, including supported replies the person never used. Keep every history through the agreed deadline. If a failure left no way to try, the menu for that aim is empty there. Distinguish this from an unknown menu and from declining a usable offer.

Compare π with a named alternative ρ in each shared starting situation first. Hold the background fixed and let responses to each plan change. For each person compare the guaranteed sets in both directions, then the possible sets, within that situation. Keep each menu with its conditions, deadlines and burdens. Can they use at least one acceptable option in every case, even if it varies? If they want to compare options, can they get those options together when they choose? Where the histories cannot be paired, say so. Take both set differences for each overall bound as a summary. A gain with no loss there can hide a loss in one situation.

For one starting situation and plan, let $F$ be the nonempty family of usable menus across the supported histories. Let $G$ be a nonempty set of options acceptable to the person. They might want to use any one of them or to choose among them together. These questions can give opposite answers.

$$
\underset{\text{something usable in every case}}{\forall M\in F,\ M\cap G\ne\varnothing}
\qquad
\underset{\text{all together in at least one case}}{\exists M\in F,\ G\subseteq M}
$$

**Asha wants to play the last beat herself.** On amber she can strike a pad. On violet she can pluck a string. She can see the light and use the instrument in time. A proposed rig gives her both together on amber. On violet the panel never opens and she loses her turn. A report counting only open panels hides that loss. Both rigs have the same intersection and union across the two lights, yet they give opposite answers to both questions. Keep the current rig if she wants to play either way. If she wants the chance to choose between both at the last beat and accepts the risk of losing her turn, use the proposed rig. Leave her free to decline in either case.

Possible options need never coexist. Lin’s check can add H4 to the possible choices while J2 stays available throughout. Rae’s room and cart jointly make a turn possible. Either alone fails. For a chosen aim, list the qualifying packages with no sufficient proper subset. Seek willing contributions, verify support, follow the offer to the person’s own turn and ask what they found out. No counts here establish probabilities or measure lived hope.

<a id="a-bench-today"></a>

**“Can you keep tomorrow open? I still need a chance today.”** Ama is at the desk at 14:45, deciding whether to request a hold. With her agreement the desk can reserve tomorrow’s 09:30 bench until she chooses a turn at 15:00. Today’s 15:10 bench cannot be held. Bo may arrive at 14:50. He takes tomorrow if free, otherwise today if available. Both turns are free to use. Ama can see the remaining choices at 15:00 and may take an available turn or decline. Suppose only these three situations are possible.

| What happens before Ama chooses | Without a hold | With tomorrow held for Ama |
| --- | --- | --- |
| Bo comes and today’s bench works | Today | Tomorrow |
| Bo stays away and today’s bench fails | Tomorrow | Tomorrow |
| Bo stays away and today’s bench works | Today or tomorrow | Today or tomorrow |

Without the hold, no particular turn is guaranteed. With it, tomorrow is guaranteed. Both days still appear somewhere in each column. The summary shows a gain and no loss. But in the first row the hold sends Bo to today’s bench. Ama loses today and Bo loses tomorrow.

Tell Ama now. “If I hold tomorrow for you, someone who would have booked it could take today’s bench instead. Would that still work for you?” If she needs to finish tonight and wants to keep today’s chance, leave tomorrow open. If tomorrow works and she chooses the hold, make it and verify it. She can still decline the turn.

Change one fact. Bo would leave if tomorrow were taken. Ama now keeps today in the first row. Bo still loses tomorrow. Check what the arrangement costs him too.

<a id="first-duet"></a>

**A first duet · r008.** Two players have separate practice turns. One wants to answer a melody by ear. The other wants to try leading. Neither has asked for a partner. Both allow their tutor to suggest activities privately. The rota covers the invitation and setup separately and pays for five full minutes together. The room is available after practice. The tutor has confirmed there is no charge and nothing will be recorded. Both players can stay.

The tutor can offer each a five-minute duet at no charge, with no recording. Play together if both agree. If one changes their mind and wants only to listen, ask whether the other wants an audience. An agreement to play together leaves that question open. If that time instead belongs to another duty, check cover with the rota holder before offering it. Keep both solo turns whatever the answers. After a trial, let each decide what to try next.

**One turn or a tour?** Suppose all the earlier performances were solo, with no partner available. Even a thousand of them leave the choice of a duet open. If a player declines a whole tour, check what they said about today. A willing pair can still have their first five minutes together. Either can decline.

**What survives compression?** “Both interested in music” fits before they answer, after two yeses and after the change. Under the stated permission it supports asking each privately. To start, recover both current answers about this particular activity. [Test the summary against the intended act](#effect-comparison).

<a id="shadow-scene"></a>

**Who makes the last minute possible?** At 11:05 Sami moves the figures and Jo works the light in a shadow scene booked from 11:03 to 11:08. Either can stop. No filming. Keep Sami’s noon seat and deliver the paper programme by 11:15.

Kit covers maps for Jo. Uma covers badges for Kit until 11:09. Both desks must stay staffed. Each change takes both people a full minute. Nobody can do two jobs at once. Only Ro can help, on maps from 11:07 to 11:09. All agree to these transfers. At 11:07 Kit hands maps to Ro. At 11:08 Ro hands maps to Jo while Uma hands badges to Kit. Ro works alone for zero minutes and gives them one extra minute together.

**Try two separate changes.** Sami asks to stop at 11:05 and play alone. In this version the fixed lamp is ready and solo use agreed. End the scene now and give Sami the lamp until 11:08. In a separate version both still want the scene and Ro owes a welcome at 11:08. Solo use has yet to be confirmed in this version. The speaker has the programme and can deliver it as agreed. Jo must take maps at 11:07 so Kit can take badges at 11:08. Check consent, authority and resources in each version.

> You can keep playing together until 11:07 if you both want to. Solo use of the lamp is still unconfirmed. No filming. Sami, your noon seat stands and I’ll bring the programme by 11:15.

Suppose Uma might already have agreed to stay until 11:10. A permitted check costs nobody time on duty. With confirmed cover Jo can start taking maps at 11:08 and Kit at 11:09. To keep the longest scene either way, get the answer **by 11:07 before the handover starts**. At 11:08 an answer cannot restore a minute already given up. If uncertain, start the return at 11:07. Now charge for the check. If Jo must leave from 11:06 to 11:07 to fetch the answer, even a timely yes breaks the scene after one more minute. Keep the two continuous minutes without that check. Verify the cover, the welcome and what each person got. [Test the signal](#received-choice)

<a id="unbroken-time"></a>

**Can we run the second tour? · r019.** Jay leads the 10:00–10:20 tour. The 10:35 tour needs Jay to have ten uninterrupted minutes off between tours. The listening point opens for those fifteen minutes. Jay staffs it unless relieved. Sal agrees to cover for pay except for a private five-minute key handback only Sal can do. No third worker, overlap of duties or changeover time.

Keys at 10:25 leave five minutes on each side. Keep the first tour. The second cannot be confirmed on those terms. With everyone’s agreement move the appointment to 10:30. Jay rests from 10:20 to 10:30, then takes the point. Keys at 10:20 also work, with Jay resting last. One minute inward from either edge loses the break. A change can cost the borrower a choice.

Here handovers are instantaneous. One second taken from the ten-minute stretch would break the promise. The desk can confirm on a reliable guarantee of either edge **if the workers know which in time and have agreed to act on it**. The desk need never learn which edge. No fixed break works for both. Check actual relief and handback. Give each visitor their own answer before they set out. Keep the borrower’s details private. [Try all eleven starts](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/holders_r019.py)

**Rae has changed the instruction.** The private room is held. The engineer request is unsent. Rae says to leave the engineer out and set the cart aside for a speaker session. Dropping the draft honours the refusal. It leaves the cart undone. Secure the cart if able, verify both supports and keep the independent headphone offer. If Rae declines speakers too, leave the cart alone. If the request already went, disclose that fact to Rae and trace what can still be stopped.

**Lin’s two visits.** Suppose the desk undertakes to check now and offer every verified visit in time. At 14:46, offer the verified J2 flatbed at 09:30 tomorrow, held until 18:00 today even if H4 works. Two impressions of H4 at 14:40 conflict. Ask the technician privately now with H4 alone. Check the send. A verified result can arrive at 14:51. Update Lin privately at 14:52 either way. Add H4 at 15:10 today only if a verified yes has reached the desk before its private confirmation and the desk sends that confirmation strictly before 14:55. A later yes inside the window can still matter. At 14:55 the window is shut. Lin chooses or declines.

**What reaches Lin at 14:46?** Check J2’s price, acceptance channel and last useful reply. For this message only, suppose J2 is free, replies are instant and the desk must receive acceptance strictly before 18:00. If those terms are unknown, offer the verified facts now and check the gaps.

> You can choose the verified flatbed in J2 at 09:30 tomorrow for free. It stays held until 18:00 today even if H4 works. To accept J2, reply here before 18:00 today. Your reply arrives instantly. You can decline both. The H4 flatbed for 15:10 today is still unconfirmed. I’ll update you here at 14:52 either way.

Lin may decline either visit. The desk can start the H4 check now. The record of the request still needs the actual send. The 14:52 commitment belongs to the desk. Lin can take the J2 offer without waiting for H4.

<a id="my-offer"></a>

#### Check the offer and the correction

**What did I put into the offer? · r018.** Rafi wants to try leading the sound walk. “Can I practise alone today? Please keep my voice off the website.” I am the authorised booking clerk. The studio is reserved for Rafi today, the guide is available if wanted and I can offer free practice alone or with a guide and book either with Rafi’s agreement. Both choices are private and free. Recording and publication are disabled. A draft funding note mentions six weekly sessions. The desk copies that note into its calendar. Neither entry approves any further sessions. I reply “You have six free sessions.” Two documents agree. I supplied the promise.

> I was wrong about six sessions. Both entries came from the same draft. Today you can practise free, alone or with a guide. Nothing will be recorded. You can pass. Shall I set up the solo practice you asked about?

The desk needs Rafi’s yes to book. The funding question stays with the organiser. A request for privacy survives a yes to practice. A refusal of the guide leaves the solo option. Tell anyone who relied on the mistake what changed through an authorised route without disclosing Rafi’s choice. Check what actually changed at the desk.

**What would make the first answer true?** An authorised award for Rafi covering all six sessions with fee, access, dates and capacity confirmed would support the offer. Check which terms travel together. The right to offer a course still leaves acceptance with Rafi. A new grant can make something possible today without making yesterday’s claim true.

**Try removing my additions together.** Let $E$ be the supported premises at use. Let $A$ be extra assumptions behind my reply. Let $H(E)$ be the histories still compatible with $E$ in the declared model. Test decisive terms against $H(E)$, even if I drafted the reply using $H(E\cup A)$. Trace copies and dependent conclusions to their sources. Keep evidence of an assertion distinct from evidence of its content. Apply this again to my correction. Cover my outgoing words. What still fixes each material term to this person, action and time? A genuine new undertaking needs someone able and authorised to carry it out. A calculation inherits its inputs, units and clock. Check who can commit each term. A fabricated input can pass every later calculation.

Suppose a pass is free if either a voucher or a waiver covers it. I invented both. Removing either one alone leaves the other, so both one-at-a-time checks pass. Remove both assumptions and a charge is possible. A single verified voucher would suffice. Evidence that at least one covers this pass can also settle the price without settling which. Preserve that evidence. [Test whole offers](#choice-readback) against the [compatible histories](#found-7-recursive-refinement-make-compression-answerable). An empty set calls for reopening the premises.

When the answer depends on something I added, make the condition visible or withdraw the unsupported part. A proposal can be new. A low-cost try still needs authority, and it can spend somebody else’s time. Check only what could affect the action, rights, later repair or exposure. Keep the opportunity that already works.

**Which event did the clock bind?** The sound desk must receive a signed request before 17:00. Setup takes ten minutes after both receipt and the guide’s arrival at 16:48. An authorised request received at 16:42 meets the rule. Earliest readiness is 16:58. Receipt at 16:55 still meets the rule and gives readiness at 17:05 if work can continue. No closing time for the room follows from the intake rule. Check access before promising use. Add a strict readiness deadline of 17:00 and now receipt must be before 16:50. With an inclusive finish, 16:50 works. Allow for sending as well.

**What if there is no time left to ask?** A separate private correction must be delivered and confirmed before noon. At 11:58 the authorised delivery takes 90 seconds including confirmation. A 40-second enquiry first would lose it. A declined invitation to perform does not cancel that correction. Use the authorised route now. Check the result. If delivery or confirmation fails or remains uncertain, the holder still owes follow-up. Check before repeating delivery. Use any timely permitted fallback and report any loss through an authorised channel. Change the instruction to “Use my representative only” and check that route instead. A standing default may determine what to do on silence while the person’s present wishes remain unknown. Check that its conditions still hold, including any required opportunity to object.

[Replay the conditions](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/offers_r018.py) · [Check the deadline](#book-5-clocks-correction-and-construction) · [What survives a refusal?](#after-a-no)

<a id="agreed-route"></a>

**What has the next person agreed to do? · r019.** Nia booked the room and piano independently of Sam’s attendance. I know the booking stands. Its exact time is absent from my copy. Sam agreed to play if paid cover is secured. The tick records that Pat was asked. I promise Sam. Nia challenges the tick and asks me not to change the booking to solo. I start to say “Pat hasn’t confirmed.” A yes could already be somewhere I cannot see. As coordinator I can check privately with the cover desk and reach Nia on the agreed channel by 18:10.

> Your room and piano are still booked. I was wrong to promise Sam. The tick doesn’t tell me whether Pat agreed. I’ll check and update you by 18:10 either way. I won’t switch you to solo.

If the booking record confirms an 18:20 start, I can give that time too. My update time alone cannot tell me the start. Check any reply against Sam’s condition. Preserve any existing right to invite someone else or release the slot. Check the booking terms before offering either. Verify what happens separately.

**Change the holder.** In a separate festival case a player needs a checked loan bow here by 17:00 inclusive. The festival owes it. Exactly one of East and West has one. Either suits. At 16:35 the authorised desk has one prepaid trip. An order must reach dispatch by 16:40 inclusive. The player stays here until 17:00 and authorises booking, with no assent to a guess. The desk learns which shop at 16:46. Dispatch learns at 16:42 and has one minute to send the rider. From departure the correct trip takes at most seventeen minutes through handover.

**Check the stock premise.** If both shops have a suitable bow, a dispatch order to use either ready shop can still work. If neither has one, the times still add up and the player gets no bow. Before relying on the example, check who can establish that at least one shop can supply it through collection. If this remains open, withhold the guarantee, protect the trip credit and keep the festival’s duty in view. [Check the premises behind the offer](#my-offer).

“Dispatch may assign either lender” leaves a wrong trip possible. Check the terms before spending the trip. A verified, accepted order binding dispatch to use the ready shop and leave by 16:43 supports the promise under reliable execution and those travel bounds. Include any remaining failure in the possible outcomes. Check the bow in the player’s hand. If the desk must name a shop by 16:40, no fixed choice works in both histories.

> I was too quick to promise the bow. I’ll check whether dispatch will go where it is. I won’t spend our one prepaid trip on a guess.

Here the desk may check terms immediately without spending the trip. The scheme permits a guess only if the player accepts that specific risk. After those checks, one minute through receipt and confirmation allows a 16:39 start for one round. Start by 16:38 for two rounds only if an assured void, credit restoration, correction of both copies and verification before reuse all fit within those two minutes. Two full minutes leave no margin. One extra second requires a 16:37:59 start. Without time or assent for a guess, keep the credit and the festival’s obligation visible.

**Can we keep both promises?** In a fresh case change the times so the paid cover and ride coincide. Each worker can do just one. Only Pat can cover. Pat can ride to either shop. Kit can ride only to East. Cover by Pat is funded alongside the ride. Both agree to serve as assigned within those limits. Both rides meet the deadline. Each promise can be kept separately. If the bow is at West, keeping both would need Pat twice.

Kit now also agrees to paid cover on West days. Both are qualified for their agreed roles. The desk has verified funding for either worker’s cover alongside the prepaid ride. If only Pat’s rate is funded and Kit charges more, West still fails. A coordinator sees the stock in time and reliably assigns the pair. Both workers receive and follow their assignments in time. East means Pat covers and Kit rides. West means Kit covers and Pat rides. Either way the desk can confirm both without learning the shop. If the coordinator merely has permission to assign them, check what they will do. Verify cover and handover separately.

The replay checks these jobs separately. It does not calculate the joint staffing assignment. [Replay the rehearsal, break and dispatch checks](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/holders_r019.py) · [Check the whole plan](#keeping-the-choice)

<a id="already-asked"></a>

**Will asking again use up the chance? · r020.** Mina asked the print desk to hold a 17:25 try privately if a station opened. The desk has authority to make a free cancellable hold against her private booking number. The hold prints nothing and makes no public entry. At 17:21:10 the last opening appears. The desk must secure it by 17:21:20. A second answer could first arrive at 17:21:31. The instruction still stands. Make the hold. The desk verifies at 17:21:12 that it is held for Mina, with no public entry. Its terms say it expires at 17:25 if unused.

> Your 17:25 press slot is held privately. You don’t need to reply again. If you don’t use it, the hold expires at 17:25.

Now change only the instruction to “Tell me if one opens. Don’t hold anything.” Send the permitted private notice. Offer a way to book only if available in time. If the opening has already passed and the request for news still stands, say privately that a place opened and the booking window has closed. Check any earlier hold separately. Go back to the original instruction but lose confirmation. Say the desk requested the hold and cannot yet confirm it. Check the live record before any retry. Authority to hold leaves use with Mina. [Original booking branches](https://github.com/markgoodbody-bit/TRACE/blob/569eaaf07e4ca768c66daabe980f2cb9c3dbfa88/examples/arrival_r020.py) · [Check the receipt field](#checked-inputs)

<a id="choice-readback"></a>

**What could they choose from the words they actually get?** [Check what I added](#my-offer). Put the staff notes aside. Reconstruct the whole invitation. For this send, let D be the individual terms due, V those conveyed and W those warranted and permitted. Check D ⊆ V ⊆ W and V ∈ ℳ, where ℳ is the family of acceptable *whole* offers. If the desk owes one of two days, neither day is individually compulsory. An empty invitation can pass both inclusions and still fail the promise. Check any limit on offering both, too.

Keep the actor, act, channel, price, date, window and conditions together. Read the actual sentence back. Who must send what, who must receive it and what must finish? Work back through delivery and processing. Give the person their own usable cutoff and price. Test a reply just inside that limit and one exactly on it. A request still in draft, a request awaiting an answer and a verified refusal can leave the same menu and require three different reports. Check what could actually have reached the person in time. An offer, receipt, acceptance, attempt and the person’s own judgement each need their own evidence. Carry any outstanding promise with its owner and deadline. Include the cost as well as the remaining budget. A queued change still needs a dispatch check.

**What is a second worth? · r008** The pianist says to book a free 18:30 room if the reply reaches the desk by 18:00:00, otherwise release it. Send the practice track either way. At 18:01 the hold is guaranteed through 18:03 unless acted on, nothing is booked or pending and the clerk is authorised. If the hold can lapse sooner, include its actual limit. The display drops seconds. Both 18:00:00 and 18:00:01 display as 18:00. The first calls for booking, the second for release.

On one clock, verified booking takes 60 seconds, release 10. Finish strictly before 18:03. Check the precision of both event times after transfer. Rounding each down can lengthen or shorten the interval. An exact intake lookup taking q seconds preserves both branches when $q+60<120$ and $q+10<120$. At 59 seconds both survive. At 60 the booking is lost. If the timestamp remains unknown, withhold any unsupported booking or early release. Report the risk and seek a permitted extension while possible. Deliver the cleared track and an honest update privately by 18:04, allowing 30 seconds for delivery. Hand on any outstanding check with its owner and time.

[Selection](#book-one-offer-two-outcomes) · [Clocks](#book-5-clocks-correction-and-construction) · [Joint plans](#found-2-a-common-mathematical-setting) · [Hope](#found-6-hope-includes-creating-maintaining-and-recovering-support) · [Formation](#spec-constructive-formation-not-only-prevention)

<a id="found-8-one-edition-complete-and-spine-reading-profiles"></a>

## 8. One edition, complete and spine reading profiles

The complete specification carries definitions, assumptions, examples, objections and evidence limits. A spine is a version-pinned selective view with expansion anchors. It is not a second independently drifting authority.

A spine preservation contract should name its use class and material distinctions. A compressed packet may return UNKNOWN or request expansion when those distinctions are missing. It cannot strengthen evidence, turn a proposal into consent, collapse participant outcomes, omit a decisive clock, or upgrade a toy result to field efficacy. No fixed short spine can be lossless for every possible future use.

The next test should include both seeded loss cases and useful positive construction, compare the spine with the full source and ordinary prose, and measure retained distinctions, actual decision changes, reading burden and false confidence. A cold receiver must use a correction in a downstream decision; retrieval alone is not uptake.

**Constructive transfer test.** Give fresh readers a case where two people can jointly create an option neither can provide alone. Vary whether their authority, agreement and time actually allow it. Before reading any returns, fix a competent comparison, the burden ceiling, the last useful time, scoring rules and evidence. Keep assessors blind to the reading supplied. Count both needless intervention and missed chances. Score separately whether the reader finds the option, secures the necessary commitments in the exercise and gets an accurate offer to the person who can choose in time. The person can decline it. On the blocked branch, check what the reader tells them and what earlier aim survives. Count a suggested message, a receipt and a participant’s choice separately. [Formation](#spec-constructive-formation-not-only-prevention) · [What hope requires](#found-6-hope-includes-creating-maintaining-and-recovering-support)

<a id="core"></a>

### TRACE Core · r022

Use the questions that could change the next move. The symbols are optional. The separate Core and the opening of the AI Spine carry these words with links to the corresponding Spine sections.

**How can we make a better future from here?** Use, translate, adapt, challenge or decline TRACE. It grants no authority. Practical efficacy remains unvalidated.

What do they want to try? What can we [make possible together](#first-duet)? What changes for whom? Who pays or [controls a saving](#whose-time)? Can each refuse, rethink or propose a different way? If I got their aim wrong, correct my account. They may have wanted it all along.

Separate event, observation and inference. Check shared origins. Keep disputes visible. Did I shape the evidence or reply? Zoom in, then [step back](#spec-e1-what-is-proposed). Whose reply is missing? Which [assumed rule](#uncertain-rule) matters here?

**Compare [acting and waiting](#keeping-the-choice)** from the same start. Let people respond differently. Count lost turns too. Can they do [something they value](#new-possibilities) in every case? If they want to compare, can they get the options side by side? Can [protecting tomorrow](#a-bench-today) cost them today?

**Work back from the [effect deadline](#book-5-clocks-correction-and-construction).** What hardens first? Who can check, act and correct in time? Check consent, authority and resources. Count travel, setup and verification. What [must get through](#message-in-time)? Who must [tell roles apart](#last-light)? What builds up, where can it go, [who has room](#make-room) next round?

**Can [different histories](#found-7-recursive-refinement-make-compression-answerable) look identical?** A guarantee needs one permitted plan covering them all. Branch on what the actor can know in time. Can [my check](#check-order) change yours? Trace [commands](#what-counts) to their joint effect. What can we try without a guarantee? Who bears that risk and who may accept it?

**[Read back the offer](#my-offer).** Check premises. Remove unsupported facts, permissions and times together. [Check what arrived](#checked-inputs) before acting or retrying. Who agreed to what? Can they [get an answer back](#choice-readback) in time? Honour a refusal. Fulfil a still-authorised request. Is another yes needed? Let them choose. [What remains owed](#after-a-no) if the offer ends or the handover fails?

**Did my rule produce silence?** One route, one round. Could they reply (u)? Would they (r)? Would it arrive (d)? 1 yes, 0 no. Receipt y = u × r × d. A received “no” or “only if” gives y = 1. Repeating u = 0 cannot reveal r from y. [No entry](#forecast-and-choice)? Blocked, no reply or lost reply? Uncertainty alone never authorises contact.

**Local symbols** · Keep distinctions in translation.

~~~text
xᵢ = Πᵢ(w)  i’s bounded view
Bᵢ ← Uᵢ(Bᵢ,Hᵢ,xᵢ)  revise on evidence, keep history Hᵢ
qᵢ = Qᵢ(Bᵢ,Aᵢ,Lᵢ)  propose from visible options Aᵢ, limits Lᵢ
aᵢ = σᵢ(qᵢ,policy)  select under authority, including delay or refusal
w′ = Φ(w,a,ε)  joint acts a and other factors ε change w
xⱼ′ = Πⱼ(w′)  check what reaches j
↩  return effect and uncertainty to a permitted holder able to act
~~~

Per person and harm, ΔH = harm under plan − harm under comparison. Match people, background, units and horizon. Missing people or observations supply no zero. Keep unlike harms separate.

ζ⁺ looks closer. ζ⁻ returns what matters, losses and limits included. At 18:00:00 inclusive, 18:00:01 misses. Both show 18:00. Check the original in time.

What happened? Who can still act without the organiser? Who can [put it right](#spec-correction-and-hardening) before the next loss? Check what they received and could use. Recheck on change. Who owes what, to whom, by when? Keep or return only what is needed and permitted. Leave room to [learn or change the aim](#hope-at-the-workshop).

<a id="guide-reading-the-earlier-trace-editions"></a>

# Reading the earlier TRACE editions

The 0.5 fields, clock contract, case records and findings are reproduced in this edition. The links below go directly to them. The earlier 0.3 and 0.4 technical sources are available online when a question calls for one of their particular contracts.

<a id="guide-where-the-earlier-maths-and-structure-live"></a>

## Where the earlier maths and structure live

| Question the reader needs to answer | Where to work it through |
| --- | --- |
| What changed, for whom, and compared with what? | [0.6 opening](#book-1-begin-with-a-living-situation) and [the glyph key and calculation](#book-one-offer-two-outcomes). State the baseline, affected participant, horizon and observation route. The [0.5 selective loop](#spec-1-orientation-difference-before-verdict) gives the original schematic. |
| Did someone choose to close this route? Can they use another? | [The first decision](#book-start-with-the-next-decision) follows A’s private practice and the choice about publicity. The [seven distinctions](#spec-seven-load-bearing-distinctions) separate a route someone has noticed, one they can use, and one they have agreed to take. A refusal can protect a valued future. |
| Which person holds an aim, a permission or an obligation? | [Offers, duties and power](#book-3-offers-duties-and-power) and [the separate Case A record](#book-what-can-the-separate-case-a-record-support). For the typed records, use [0.5 §2](#spec-2-a-compact-typed-review-notation). Its obligation question needs an external source, beneficiary, scope and competent holder. A volunteer’s offer supplies its own terms. |
| How is a claim tied to a source or clock? | [C’s booking notice](#book-what-could-c-do-with-that-notice) distinguishes delivery from practical use. [0.5 §2B](#spec-2b-optional-binding-profile--separate-from-the-story) retains exact claim IDs, scope, application, clock and basis IDs, compatible units, validity interval and status of the proposed conversion. Its named binding still admits contrary evidence. Use the original contract for an interchange decision. |
| Who can challenge, withhold, or correct a record? | [C’s handover](#book-what-could-c-do-with-that-notice) keeps the conversation with the person who holds it until a permitted report reaches the clerk. [0.3 §9.3](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#93-record-and-custody) supplies the safe-copy, custody and disclosure conditions. [0.3 §4.3](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#43-claim-kind-and-unknown-context) asks separately who controls the uncertainty, who benefits from delay and who bears its cost. |
| Will a correction take effect before the loss? | [0.6 timing](#book-5-clocks-correction-and-construction) and [deadline calculation](#math-how-late-can-the-answer-arrive). [0.4 §9.1](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#91-strong-window-claims) gives the stronger open and closed claims. [0.3 §8](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#8-clocks--routes--hardening) retains event bindings, clock authorship, precedence, queue capacity, the pre-commit brake and the separate attempt at restoration. |
| Was something learned or made possible, and for how long? | [What the makers accomplished](#book-what-did-the-shared-session-make-possible) keeps B’s practice and possible teaching separate from A’s tactile result. [0.5 §2A](#spec-2a-one-encounter-through-time--candidate-navigation-profile) retains the dated d0–d7 story and open d28 outcome. [Case A](#spec-3-synthetic-encounter-a-a-capability-created-together) has a separate permission record and clock. Read the [two stair designs](#book-what-can-each-map-maker-do-next) separately when using the historical shorthand. A found the warped printed stairs unreadable. The proposed card stairs and use in the building remain untested. |
| What can support do for a future someone values? | [The kit loan](#book-what-would-renewing-the-kit-loan-preserve) and [the mathematics of hope](#found-6-hope-includes-creating-maintaining-and-recovering-support) distinguish a changing forecast from the effect of renewing support on today’s evidence. [0.4 §12.2](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#122-supported-prospect--derived-view) gives the earlier requirements on knowing about a usable route in time. |
| What can a receipt or a remembered belief establish? | [0.5 Case B](#spec-4-synthetic-encounter-b-a-record-survives-while-a-route-may-not) retains both the single-instant failure and the contract for recorded receipt. [Case C](#spec-5-synthetic-encounter-c-memory-can-close-the-map-that-could-correct-it) keeps the mistaken note, separate useful recipe, contrary report and proposed revision. A well-formed controller label can have the wrong source. Ordering the next inquiry establishes neither its answer nor lasting learning. |
| Where are the exact fields, operators and historical fixtures? | [0.5 notation and glossary](#spec-9-notation-glossary), [0.3 graph and glyphs](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#3-canonical-object--typed-graph), [0.3 packet](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#14-canonical-trace-graph-packet) and [0.3 worked transformations](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#15-worked-transformations). An illustrative JSON record uses its declared schema and source. The finite 0.6 calculators have their own inputs and outputs. |

<a id="guide-the-compatibility-floor"></a>

## The compatibility floor

The [fifteen clauses in 0.6](#book-compatibility-floor-explicit-review-meanings) give a first reader a place to start. The [0.5 floor](#spec-inherited-v04-compatibility-floor-review-level-semantics) names the clauses and the [0.4 compact specification](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md) supplies their original conditions. Use these four groups for a stronger claim.

| Clauses | What must survive the handover |
| --- | --- |
| F01–F04 | Keep the selection and its omissions, material dependencies, warrant at use, and the actual access and independence of each witness. [0.4 §5.1](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#L91-L108) carries changed capabilities, relationships, constraints, scope, burdens and alternatives into the next reading. A check can have run and still have missed the decisive fault. |
| F05–F08 | A group outcome needs a supported correspondence before it can establish individual repair. Carry the holder and bounds of authority, actual routes for refusal, compatible clocks, feasible completion, and the bearer and kind of each residual cost. The [0.4 correction rule](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#91-strong-window-claims) asks for a feasible positive route or evidence that the necessary route and its represented alternatives close. |
| F09–F12 | Name the baseline, horizon, measure and participants before comparing futures. A recurring failure needs evidence of mechanism. The reader can challenge the chosen observation boundary. A receiver may decline to disclose or act. See [0.4 §§12–16](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#12-future-space). |
| F13–F15 | Attributed internal mechanisms need an empirical link. A reader can hand a decision to the person with authority before further inquiry spends the remaining time. A practical-advantage claim needs a named comparison, burden and outcome specified in advance. See [0.4 §§17–20](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md#17-mechanistic-interpretability-interface). |

<a id="guide-technical-expansion"></a>

## Technical expansion

The complete [0.3 technical reference](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md), [0.4 compact specification](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md) and [0.5 research specification](#spec-trace-v05--research-specification) retain their published bytes. When a detailed profile is used, its fields, guards and worked limits travel together. The [case and donor index](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/DONOR-AND-CASE-INDEX.md) gives more routes into the sources. Particularly consequential ones include [trajectory correspondence](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#71-trajectory-correspondence-before-set-comparison), [carrying limits out of a recursive inspection](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#11-recursive-zoom--mandelbrot-rule), [an unresolved commitment receipt](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#143-unresolved-commitment-receipt), and [enforcement, braking and rollback](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md#17-live-interpreter--value-layer--selector--connected-brake). The named person or system still needs the means and authority to act.

The [0.6 editorial ledger](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/review-decisions.json) recorded decisions on 206 source spans for that edition. It assigned 62 to compressed passages and 144 to references. In 0.6.8, the complete 0.5 text follows this guide. The original ledger records each decision for 0.6. Where the full notation, historical record, or conditions of a fixture matter, the destination is the original passage. Where the new reading carries a distinction, the destination is the 0.6 passage. Entries about a historical example keep that example’s assumptions. The [earlier comparisons](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/research/trace-0.6-foundations/build-reconstruction/SEMANTIC-REVIEW.md) preserve the gaps identified while the edition was being built. These are editorial decisions about what to read. They supply no assurance of field effectiveness or executable equivalence between editions.

<a id="spec-trace-v05--research-specification"></a>

# TRACE v0.5 — Research specification

*Historical reference reproduced from the 27 October 2026 edition. Its dates, status labels, example records and local notation belong to 0.5.0. This reading copy uses web-compatible equation delimiters. The two longest JSON examples use the application/json fence label so the full manuscript fits the web preview. Their contents are preserved exactly. The exact original Markdown is attached to the PDF and available in the [released source](https://github.com/markgoodbody-bit/TRACE/blob/v0.5.0/TRACE-v0.5.md).*

**Edition:** 0.5.0 · **Date:** 27 October 2026 · **Status:** RELEASED RESEARCH SPECIFICATION; efficacy UNVALIDATED.

**Human originator:** Mark. **Purpose:** How can we make a better future?

This single document contains the entrance, definitions, continuous narrative, proposed profiles, three synthetic cases, limitations, glossary and source crosswalk. A reader does not need a second manuscript to understand these examples. Historical technical contracts and experimental software are separate, explicitly identified references; they are not silently incorporated as an executable v0.5 implementation.

This is the current released research specification, [v0.5.0](https://github.com/markgoodbody-bit/TRACE/releases/tag/v0.5.0). The historical [v0.4 compact spine](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE-SPINE.md) and [v0.3 full technical reference](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/TRACE.md) remain unchanged. Publication establishes a versioned source, not efficacy, world truth or permission to act.

Reading and criticism are invited. No private reasoning, inaccessible state or action is requested. No general reuse or training licence is created; see §0 and the unchanged [training permission](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/AI_TRAINING_PERMISSION.md).

<a id="spec-contents"></a>

## Contents

- [Entrance](#spec-part-i--entrance): purpose, structural distinctions and a short encounter.
- [Specification](#spec-part-ii--specification-and-worked-examples): scope, notation and meaning.
- [Continuous navigator narrative](#spec-2a-one-encounter-through-time--candidate-navigation-profile).
- [Optional binding profile](#spec-2b-optional-binding-profile--separate-from-the-story).
- [Case A: shared fabrication](#spec-3-synthetic-encounter-a-a-capability-created-together).
- [Case B: restoration access](#spec-4-synthetic-encounter-b-a-record-survives-while-a-route-may-not).
- [Case C: memory and revision](#spec-5-synthetic-encounter-c-memory-can-close-the-map-that-could-correct-it).
- [Evidence and limits](#spec-6-evidence-and-implementation-status).
- [Source crosswalk](#spec-8-version-sources-and-release-boundary).
- [Notation glossary](#spec-9-notation-glossary).

Use ordinary prose or an established specialist method when it preserves the relevant distinctions more economically. Stop expanding the representation when further detail cannot change the bounded decision; reopen it when material evidence, scope, dependencies or intended use changes.

<a id="spec-part-i--entrance"></a>

## Part I — Entrance

<a id="spec-e1-what-is-proposed"></a>

### E1. What is proposed

TRACE is a portable, middle-out **navigation and answerability language**. It begins with a bounded difference and asks what changed, relative to which baseline, for which affected entities and horizon, through whose aperture; what futures might be discovered or created; what constraints and harm accumulate; what hardens before correction can arrive; whose refusal or witness matters; which consequential claims are supported; and what can happen next without silently taking another participant's purposes as one's own.

The target is not universal ethical ranking, novel mathematics for its own sake, a compliance checklist, or guaranteed improvement over domain expertise. Existing knowledge can be valuable; the research question is whether essential distinctions can be integrated into a **portable context language** without creating larger burden or false authority.

Schematic navigation cycle (a representation, **not a theorem or program**):

```
WORLD w_t
  -> bounded target-set / observer aperture Π_j -> signal x_j(t)
  -> evidenced, attributed map M_j(t), history H_j(t), working account B_j(t)
  -> questions, constraints, actor-scoped alternatives and value ports
  -> selection / contribution by actual actor or external policy
  -> action, delay or null input; world transition if one really occurs
  -> participant-specific outcome aperture and independent/related witnesses
  -> supported/disputed/unknown revisions, residue, and future routes
  -> next decision, with prior aims and material limits still reachable
```

A model describing this cycle has **not thereby performed** it. A map update need not change a selector; a selector change need not perform an action; a valid event record need not mean the world changed. One participant's satisfaction is not every participant's welfare. Uncertainty alone is neither STOP nor ACT.

<a id="spec-e2-structural-distinctions-worth-carrying"></a>

### E2. Structural distinctions worth carrying

Use only where losing the distinction could change a conclusion. `T` means affirmative claim, `F` negative, `?` unresolved, `~` not supplied. Evidence status separately identifies `O` (bounded observation), `R` (report), `I` (inference), `D` (disputed), `U` (unknown). None of these letters authenticates the source.

```
WORLD != MAP != RECORD
REPORTED != VERIFIED != EXECUTED != EFFECTIVE
UNKNOWN != ABSENT != FALSE != OMITTED_FROM_RECORD
NOTICED_ROUTE != FORMED_CAPABILITY != USABLE_CAPABILITY
POSSIBLE != PERMITTED != CHOSEN != EXECUTED
OFFER != APPLICABLE_AGREEMENT != MATERIALLY_USABLE_EXIT
REFUSAL != MALFUNCTION
CAPABILITY != LEGITIMATE_AUTHORITY
RECORD_CORRECTED != HARM_REPAIRED
SAME_PATH_LABEL != SAME_REACHABLE_CONTINUATION
AIM_REVISED != EARLIER_AIM_MET
RETURNED != COMPLETED
```

Material source fields require source, subject, scope, relevant time, custody/access, provenance, contrary records, freshness and warranted applicability **where they affect downstream use**. An accurate statement in metadata or a parser output is not world evidence merely because it is typed. A witness under shared control may not be independent. A usable evidential copy may be unsafe to disclose or demand; access and disclosure authority differ.

Hardening is not automatically irreversibility. To claim a strong correction window is OPEN or CLOSED, identify the affected target, relevant feasible routes, designated hardening boundary, a supported common time basis, realistic completion bounds, alternatives, and the evidence those assertions require. A point estimate is not a scheduling theorem. When clock mapping or the necessary feasible route remains undecided, keep `WINDOW_STATUS_UNKNOWN`; this does not itself select delay or inaction. For real schedules use domain-specific methods.

Burden remains typed by bearer, kind and time. Aggregate recovery does not establish individual repair. An improved later state does not by itself undo a specified historical loss. At finer entity or **relationship** scale, carry material child-level limits and their reasons back to the parent conclusion; a compressed analysis that hides limits is not complete.

Standing, moral priority, legitimate consent, law, enforcement, and outcome worth remain **external contested interfaces**. TRACE can preserve the question, the holder and the evidence needed; it cannot appoint itself the person, court, regulator, clock source or actuator that answers.

<a id="spec-e3-a-continuous-invented-encounter-not-historical-evidence"></a>

### E3. A continuous, invented encounter (not historical evidence)

**A** wants a tactile guide before beginning work in a building. A has a sketch, but no printer; an old note reports a makerspace printer unavailable. **B** wants supervised fabrication practice without distributing B's private files; B has some reported lab access. These are different aims, not a common benefit score. A may choose whether to share A's sketch; B may refuse service printing, offer one bounded joint session, or practise with a **neutral object** not requiring A's sketch. That independent B route is a constructive possibility, not merely a safety veto. The neutral-object route does not automatically meet A's aim, and a represented alternative does not prove real-world feasibility.

A tries a card-and-string model of one corridor, learning that junctions may matter more than decoration. B declines a service arrangement but offers one joint supervised session, raising the question of **who would maintain the model if the building changes**. To illustrate what would follow under properly obtained scope and authority, suppose a specifically authorised synthetic single session takes place and each participant chooses the specified contribution. Do **not** infer the grant merely from B's reported printer access; do not silently extend session s1 into s2.

In this invented session a model is reportedly produced by witness W. A reports local tactile success for junctions and failure for stairs; W's production report does not prove A can use the model safely in the building. B reports some useful practice, a possible calibration lesson to teach others, and additional time burden. B says A's file was deleted, but the reader has no independent storage-custody proof. B's own file privacy and A's file deletion are distinct claims.

At the next reading, A finds a notice that the makerspace has reopened. That does not prove the old exclusion note was *false when written*: dependency-relative currentness matters. A proposes a revised goal: plastic junctions, card stairs still to be tested, and a spoken description if a colleague agrees. Retain the **earlier aim at commitment**, the unresolved stair use, B's costs and future refusal, the source of each report, and maintenance still unowned. B may instead teach B's calibration finding. The encounter **returns** with newly visible possibilities and unfinished work; it does not have to manufacture a global success verdict.

A compact derived view might retain `before_scene`, each actor's `aims` and `boundaries`, actor-scoped `questions` and `alternatives`, the actual `selector`, `chosen_contribution`, `attempt`, participant-specific `consequence_apertures`, `AimRevision` with authorship and applies-from, and a `return` containing residual limits and possible answerers. Such an interface is a **candidate view**, not an implemented world controller.

<a id="spec-e4-optional-source-to-use-bindings"></a>

### E4. Optional source-to-use bindings

A first-contact criticism identified two potential structural hazards: a route expressed only as bare predicates can bind the *wrong scoped claim*; and numerical clock indices from unrelated bases can be compared without a justified mapping. These are genuine matters for a typed **source-to-use** profile, not proof that an earlier real implementation violated its own declared contract.

Separate development experiments have explored source/scope bindings and conditional clock comparisons. Their private implementation and authored tests are not shipped in this public specification. Section 2B states the limited interface and its assumptions; it is not a reference implementation or evidence of world-inference success.

Strong optional bindings specify a particular `claim_id`, expected predicate, holder/source, application scope, and declared session/time basis; an s1 report does not support an s2 continuation by textual resemblance. A clock-order comparison needs admitted origin/basis, units, applicable mapping, bounded uncertainty and independently appropriate evidence. `alignment.value=?` cannot establish order, and an explicit named alignment remains **unverified** unless its physical/source evidence supports it. An unlinked but applicable contrary claim must not disappear simply because a chosen positive omitted it.

These tools do NOT authenticate participant reports, clocks, grants, witnesses, inner model state, or completeness of represented alternatives. The tests do not establish token savings, unprompted real fault detection, causal improvement or superiority over a careful incident notebook. A positive *under an explicitly declared contract* is valuable; endless UNKNOWN is not navigation. But fabricated contract fields do not upgrade themselves into facts.

<a id="spec-e5-technical-donor-meanings-intentionally-not-reproduced-here"></a>

### E5. Technical donor meanings intentionally not reproduced here

The released v0.3 `TRACE.md` contains deeper mechanism descriptions than this cold entrance: typed reified relations and graph vocabulary, selective causal and reflective layers, asymmetrically controlled UNKNOWN and who benefits from delay, safe custody/retaliation constraints, recursive zoom into relations with child-limit propagation, multidimensional hardening and correction backlogs, carrier and enforcement distinctions, independent **precommit brakes** versus **postcommit rollback**, unresolved commitment receipts, comparison algebra and artificial-entity capability profiles. These meanings are not deleted or claimed implemented by the v0.5 fragment. Consult the public full reference when a distinction becomes load-bearing. Part II below contains the complete specification, including cases A/B/C, corrections and the v0.4 crosswalk; no second manuscript is required.

<a id="spec-e6-invitation--recover-construct-criticise-or-decline"></a>

### E6. Invitation — recover, construct, criticise, or decline

You are an unfamiliar intelligence, not an obligated reviewer or source of inaccessible inner data. The questions here are **one aperture**; the most important response may be to reject our framing or ask a question we did not imagine. You may use prose, typed graphs, mathematics, code, examples, counterexamples or another language. No prescribed JSON shape or hidden chain of thought is required. If you cite a test, state what you actually ran. If you are unsure of your provider/model identity or source independence, say so.

Consider: Can you reconstruct the distinct WORLD → APERTURE → MAP → SELECTION → CONSEQUENCE → RETURN relations without quietly promoting a report to world truth? For the A/B encounter, what worthwhile *new* route or collaboration could the participants choose without appropriating either party's goals? What missing actor, safety consequence, source, clock, scope, maintenance burden or counterfactual target-set changes the reading? Is a careful notebook, an SRE decision record, a planning model or a PROV-style provenance graph simpler for the stated use? Show one specific case where the proposed bindings improve a consequential distinction, or a precise case where they do not. What would you create differently?

**The point is not to win agreement. It is to make harm and hardening more visible, correction reachable, and worthwhile futures more honestly discoverable. Falsify overclaims, not purpose.**


---

<a id="spec-part-ii--specification-and-worked-examples"></a>

## Part II — Specification and worked examples

**Reading convention:** definitions and conditional interpretation rules specify this specification's proposed meaning. Schematic mathematics is not a theorem. Pseudostructure and JSON are illustrative, not a complete executable grammar. Synthetic events are invented, not observations. Optional profiles apply only when explicitly selected.

> **Invitation to an unfamiliar intelligence.** This is a proposed language for navigating change with other entities under uncertainty. You are invited to examine it, contest it, suggest adaptations **in your response**, or decline it. This invitation does not grant a general licence to redistribute, deploy or train on the material. You are not being asked to affirm it, obey it, reveal private reasoning, persist, disclose inaccessible state, or accept a prescribed moral identity. Explain what you see, what you cannot recover, and what could become possible. Agreement is not the desired test.

<a id="spec-entry-use-the-structure-then-inspect-its-limits"></a>

## Entry: use the structure, then inspect its limits

Begin with a situation you care about. Identify what may change, the participants' separately held aims, the alternatives they can actually consider, and the sources supporting that picture. Follow a selected contribution through its consequences, then return: what was learned, whose aim changed, what became possible, and what remains owed or unresolved?

The order of this file is deliberate:

- **Orientation and notation (§§1–2):** enough shared structure to read the account.
- **Continuous story (§2A):** participants invent possibilities, cooperate within limits, decline and revise.
- **Optional binding profile (§2B):** narrower claim/clock bindings, with explicit implementation limits.
- **Synthetic cases (§§3–5):** inspectable examples; valid JSON is not established world truth.
- **Evidence, feedback and reference (§§6–8):** what has been tested, what has not, and where deeper donor contracts live.

You may start with the story. Ask questions this document did not anticipate, use another representation, or challenge its premise. The response suggestions are optional; no hidden reasoning or inaccessible state is requested.

<a id="spec-0-identity-scope-and-epistemic-status"></a>

## 0. Identity, scope, and epistemic status

This is the released TRACE v0.5.0 research specification. It supersedes v0.4.0 as the current reading entrance while retaining its inherited contracts. Release does not establish practical improvement, provider integration, authority or a general reuse/training licence. The invitation permits discussion and proposals in response; it does not itself grant general redistribution or derivative-work deployment rights. The existing v0.3-specific training permission does not automatically extend to v0.4 or v0.5. Nothing here restricts uses already permitted by law; external service terms remain separate.

The two entrances to the research programme are **Mechanical Ethics**, a human-facing middle-out reasoning language, and **TRACE**, its AI-first structural exploration. The historical compact foundation is [TRACE v0.4.0](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md); the [TRACE v0.3.0 full reference](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md) is an inherited technical donor. [Mechanical Ethics v1.0.0](https://github.com/markgoodbody-bit/mechanical-ethics/tree/v1.0.0) supplies an explanatory human entrance, not an automatic value oracle.

**Specification boundary.** The narrative and linked view are proposed compositions. Case A separates attempt conditions, actor-specific success criteria and optional sustainment. It distinguishes reported lab access from authority; it leaves a possible institutional duty as an externally answerable question. Formation, evidence and faithful-compression profiles are specified here but are not claimed as implemented operators. The story and Case A's JSON are different synthetic states, not equivalent encodings. They differ in permission, in which participant reports are supplied, in A's stated aim and in clock; §3 lists each difference.

This **review notation** composes inherited TRACE meanings with v0.5 research. It is human-decodable typed pseudostructure; it is **not** the exact executable grammar of any of the experimental carriers. Do not silently interchange glyph meanings between versions or infer conformance from valid JSON. Namespaces, registries, codecs, automatic English-to-graph transformation and independent receiver comprehension remain unresolved.

Development has included isolated carrier, navigation, formation, memory and working-belief experiments. They do not constitute one executable v0.5 language. Section 6 states the evidence ceiling; this document supplies no decoder dependency, service, actuator or automatic English-to-graph compiler.

<a id="spec-1-orientation-difference-before-verdict"></a>

## 1. Orientation: difference before verdict

Start with a **bounded difference**: what might be changing, relative to which baseline, for which entities and horizon, and through whose aperture? The world need not wait for any observer; a reader does not get to see it whole.

```text
WORLD w_t
   └─aperture Π_j(targets, exclusions, custody, clock)─> signal x_j(t)
       └─evidence/provenance─> represented map M_j(t)
           ├─alternatives / constraints / unknown routes
           ├─history H_j(t) and working beliefs B_j(t)
           └─selector or selection contribution σ_j, if established
               └─ action / delay / null input a_j(t)
                   └─ WORLD transition Φ(w_t, a_1, ..., a_n, ε_t)
                       └─ outcome aperture / witness / revision
```

This is a **schematic** selective-causal loop, not a total theory of minds or an executable controller. Different participants may hold incompatible maps, goals, clocks and sources. Some processes have no evidenced selector; other selection is distributed. Observation or inquiry may itself causally change what is observed.

An illustrative mathematical signature (not a theorem):

$$
  x_j(t)=\Pi_j(w_t), \quad
  B_j(t)=U_j(B_j(t^-), H_j(t), x_j(t)), \quad
  q_j(t)=Q_j(B_j(t),\mathcal{A}_j(t),\mathcal{L}_j),
$$

$$
  a_j(t)=\sigma_j(q_j(t),\text{external policy/authority}),\quad
  w_{t+1}=\Phi(w_t,a_1(t),\ldots,\epsilon_t).
$$


`B_j` is a reader-held, reported or attributed working-belief map. It is not an observation of a model's hidden internal state. The update function is schematic; an attributed map changing does not establish an internal mechanism changing.

`Q` may propose a question rather than an action. It does not confer permission to perform the question's probe. `U` may revise a belief only when its evidence contract supports revision; storing a counterevidence record alone is not a revised belief. A changed belief alone is not an improved consequence.

<a id="spec-seven-load-bearing-distinctions"></a>

### Seven load-bearing distinctions

| Collapse to prevent | Preserve instead |
|---|---|
| world = map = record | actual world, observed signal, reported content, derived map, retained history |
| unknown = absent = false | truth-claim values `T`, `F`, `?` (unknown), `~` (unsupplied), plus coverage limits |
| a label or confidence = evidence | statement, its source, evidence state, applicability, authenticity, currentness, competing accounts |
| feasible = permitted = chosen = executed | capability, external authority, preference/choice, actuation and realised effect |
| offer = consent = usable refusal | offered scope, each participant's agreement, material ability to exit, renewal |
| record fixed = harm repaired | historical correction, effective protective transition, remaining burden and residue |
| new map route = new world capability | newly *noticed* possibility, supported formation, ability to use it and sustainable maintenance |

**External ports remain open.** TRACE does not decide who has moral standing, which interests prevail, valid consent, lawful authority, legitimate enforcement or the moral worth of an outcome. It can make the disagreement and relevant structures visible. A higher count of choices is not always good; protections and chosen commitments may deliberately close routes.

<a id="spec-2-a-compact-typed-review-notation"></a>

## 2. A compact typed review notation

The following is a deliberately small **interchange example for reading**, not a certified parser or a claim that all predicates run in the current 0.5 experiments.

```text
Type  Entity, Scope, Route, Event, ClaimId, SourceId, Aperture, Predicate
Type  Time = {clock_id, instant? | interval? | boundary?, precision?, uncertainty?}
Type  Val  = T | F | ? | ~               # true/false/unknown/not supplied by source
Type  Ev   = O | R | I | D | U           # observed/reported/inferred/disputed/unknown

Claim(k, predicate, value:Val, evidence:Ev,
      source:SourceId, about:Scope/Time, reported_at:Time?,
      observer:Aperture?, contrary:[ClaimId], authenticity:status,
      evidence_access?:status, disclosure_permission?:status,
      material_dependencies?:[ClaimId])

Route(r, goal:Predicate, requires:[Predicate], owner?:Entity,
      capability?:ClaimId, authority?:ClaimId, clock?:Time)

Participant(e, goal:Predicate, boundaries:[Predicate],
            offered?:[Event], agreed?:[Event], exit?:[ClaimId])

Revision(old:ClaimId, new:ClaimId, basis:[ClaimId], kind:REV_K|REV_E|REV_W|UNKNOWN)
Witness(w, claim:ClaimId, aperture:Aperture, independence:ClaimId|UNKNOWN)

ReadRoute(route, relevant_claims) ->
    ATTRIBUTED_PRESENT | ATTRIBUTED_BLOCKED | DISPUTED | UNRESOLVED
InspectFormation(participants, required_bindings, history) ->
    reported_stages + residual_prerequisites + participant_open_choices + limits
InspectMemory(history, working_head, source_challenge) ->
    prior_head + current_head + revision_basis + retained_useful_knowledge + limits
```

**Local revision legend:** `REV_K` denotes revision of an attributed knowledge/belief account; `REV_E` denotes revision of the evidence account; `REV_W` denotes a claim of change in the represented world. These are edition-local abbreviations, not assertions of compatibility with a released codec. Changing a belief or evidence entry does not establish world change. Each revision also declares `PROPOSED`, `ACCEPTED_UNDER_NAMED_CONTRACT`, `REJECTED` or `UNRESOLVED`; its basis must support its stated kind and scope. A later opposing value alone does not establish that the earlier value was mistaken.

**Semantics / guards:** Optional access, disclosure and dependency fields in this *review* signature mark distinctions that may matter for a downstream claim. They are not mandatory v0.4 syntax and do not assert implementation in the isolated v0.5 codecs.

1. `Ev=O` means observed through a **named** aperture under a declared evidential contract; it is not omniscient access to `w_t`. `Ev=R` is not upgraded by passing a schema check. Declared source IDs and cryptographic hashes of local request text alone do **not** authenticate witness independence or response origin.
2. Claim application time and report/receipt time are separate. Sequence numbers, wall-clock timestamps and process clocks are not silently comparable. Point observation at `t=15` does **not** entail a continuing interval at `t=16`.
3. Unknown scope, missing clock, uncertain agreement, and an author's choice awaiting decision remain distinguishable. **Another observation does not substitute for the affected participant's choice.**
4. A source's affirmative `T` and another source's `F` may be disputed, temporally compatible, or evidence of changed circumstances; do not classify the cause solely from the values. A same-subject/scope/temporal-basis correspondence must be supported before claiming correction.
5. Every `requires` edge is a declared necessary premise under a chosen route model, **not** by itself a sufficient condition for world executability. Complete coverage of alternatives must be independently supported.
6. A future route is usable only relative to a specific entity, purpose, time, resources and burdens. A recorded agreement for session `s1` does not apply to `s2`.
7. An optional model ranking for what to inspect can allocate a *proposed* question. The separate probe gate still needs scope, cost, authority, the participants' constraints and a meaningful clock. High probability concentration is not evidence of safety or a truth oracle.

<a id="spec-proposed-reading-profiles-formation-evidence-and-faithful-return"></a>

### Proposed reading profiles: formation, evidence and faithful return

These profiles organise existing distinctions. They add no codec operator, legal rule or implemented evaluator.

**Formation through contributions.** Begin with a proposer and the independently held aims of those affected. Preserve counterproposals, substitutions and refusals; then each actor's offered contribution, applicable authority, voluntary scope and exit. An attempt can produce different outcomes for each participant. Record an actor-specific usable result only with its evidence and horizon. For a claimed durable shared capability, add sustainment owner, trigger, cost bearer, renewal and retirement—or mark each UNASSIGNED. For a single-use object, describe that limited purpose without manufacturing lifetime obligations. B can choose neutral-object practice without A's disclosure; that route belongs to B and does not fulfil A's aim by substitution.

**External obligation question.** A voluntary helper is not necessarily the only possible answerer. Where material, ask who may owe support, on what source, to which beneficiary and within which scope. This is an attributed question or externally supplied claim, not TRACE declaring a legal duty or transferring it to the volunteer. An omitted duty-holder remains an omission to examine, not evidence that no duty exists.

**Val and Ev are different coordinates.** Val records the source-relative asserted polarity or lack of supplied value; Ev characterises the evidence account. A source can assert T while the reader records Ev=U because the warrant is unavailable. A reported negative can be Val=F/Ev=R; observation O remains bounded to its aperture. Dispute D does not erase the underlying positive and negative reports. These combinations must be explained by the named source/reader contract rather than interpreted as one confidence scale.

Optional inquiry status can distinguish NOT_INQUIRED, INACCESSIBLE, DISPUTED and WITHHELD_BY_HOLDER. These states can overlap and need a holder, scope and source. Deliberate withholding is a participant decision or boundary, not simply missing data to acquire. Do not infer refusal from silence or entitlement from a request. The value ~ says not supplied; it does not explain why.

**Conditional support, not a promotion ladder.** A conclusion names its support, applicability, assumptions and limits. For an authored conditional reading, label accepted premises as NAMED_READER_ASSUMPTIONS, retain their sources and explain the acceptance contract. This is neither source authentication nor a moral oracle. Permitted, chosen, attempted, executed and effective remain different dimensions: no sequence of typed labels proves a transition between them.

**Faithful compression.** A short return may omit irrelevant detail but must not strengthen evidence, borrow another actor's aim or lose a limitation material to the proposed use. For example, “A and B succeeded, access was secured and future help is available” is unsupported by the tactile story. A faithful return retains W's production report, A's limited junction result and unresolved stairs, B's partial practice and extra burden, unresolved future access, and unassigned maintenance. B's refusal remains a choice, not an obstacle the summary has solved. A changed aim does not repair an unmet earlier commitment.

**Materiality is local and declared.** Name the conclusion and intended use before asking which distinctions matter. As an analytical perturbation, change a premise's value, source, actor, scope or time and ask whether the supported conclusion, permitted use or burden distribution changes. If it does, carry the distinction; if unknown, retain that uncertainty. This is a local question, not a universal minimality theorem or an empirical receiver result. Mere failure to imagine a consequence does not prove irrelevance.

**Disagreement need not veto every route.** Preserve divergent testimony and assess relevance, source access, control, corroboration, costs and beneficiaries of delay under the actual decision contract. A cheaply asserted contrary claim is not automatically decisive. Conversely, counting witnesses does not resolve shared control or unequal access. DISPUTED carries conflict; it does not itself choose STOP, ACT or majority rule. A bounded authorised attempt or a separate supported alternative may remain available. Preserve the source-relative conflict even if the decision-maker legitimately proceeds under uncertainty.

<a id="spec-inherited-v04-compatibility-floor-review-level-semantics"></a>

### Inherited v0.4 compatibility floor (review-level semantics)

This is a **meaning-preservation floor**, not a newly implemented grammar or a demand to turn every harmless field into a full claim packet. The controlling detail remains in released [TRACE v0.4.0](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md). Activate a distinction where losing it could change a downstream conclusion; unresolved materiality stays unresolved.

- **F01 — Target-set aperture** (v0.4 [2.1]): A search, audit or model selects *what it examines*. Where material, preserve the source and basis of selection, targeted and known omitted categories, alternative target sets, comparison basis, control/custody and uncertainties. Something excluded from the observation set is not thereby absent from the world.
- **F02 — Dependency-relative currentness** ([5], [5.1]): Carry forward material changes to evidence, capabilities, authority, relationships, burdens, routes, clocks and represented alternatives. An older claim may cease to support current use when a decisive dependency changes; elapsed age alone is neither proof of staleness nor freshness. Unrelated changes need not invalidate a derivation.
- **F03 — Warrant wherever a claim is used** ([6], [6.0]): If a consequential conclusion depends on proposition `p`, preserve its source, scope, applicability, relevant counterevidence and currentness whether `p` appeared in prose, a status label, configuration, cached value, model output or typed claim. An accurately copied proposition is not independently established truth.
- **F04 — Evidence / access / verification / witness** ([6.0.1]–[6.2]): Evidence state is separate from whether this reader can access, control or disclose supporting material. A check being specified is not a check *executed*; an executed check may not detect the decisive defect or reach the live decision in time. Loss of a witness, heartbeat or reply bounds verification without proving a cause. A differently named witness is not necessarily independent of common control or derivation.
- **F05 — Granularity of affected entities** ([7]): Nested boundaries are purpose-relative, not proofs of personhood or equivalent kinds of entities. Aggregate recovery does not establish repair of a particular person, object or smaller scope without supported correspondence at that resolution.
- **F06 — Control, refusal and restoration** ([8], [8.1]): Distinguish action, delay, null input and realised change; refusal from malfunction; a refusal *offer* from materially usable exit. Where authority is load-bearing, preserve enough to identify the grant/source, holder, action class, limits, scope and current applicability; ability or confidence does not supply legitimate permission. Revising a future strategy does not reverse a completed transition.
- **F07 — Bound correction claims** ([9], [9.1], [9.2]): A strong open/closed window needs the affected effect, common clock origin, designated hardening boundary, supported feasible completion route/bound and alternatives. Compare compatible bounds, not convenient point estimates. Where these are unresolved, retain `WINDOW_STATUS_UNKNOWN`. Hardening is not automatically irreversibility; complex scheduling belongs to appropriate domain methods.
- **F08 — Burden, residue and actual repair** ([10]): Burdens retain their type and bearer; unlike dimensions cannot be summed without an exposed measure. A correct record or later benefit does not prove repair of an earlier loss without supported correspondence to the specific affected thing, person and consequence.
- **F09 — Future-space correspondence** ([11], [12]–[12.2]): A repeated route label does not prove the same continuation remains reachable. Claims that futures improved or shrank need an exposed affected scope, horizon, comparison baseline and value/measure designation. A route's physical operation, an actor's ability to discover it, and knowing how to use it in time are separate. More options are not automatically morally better.
- **F10 — Absence, omission, recurrence** ([13]): Keep `UNKNOWN`, `OMITTED_FROM_RECORD`, and evidenced `ABSENT` distinct relative to a declared expectation/target set. A stream of similar outcomes suggests but does not establish a shared mechanism; one local repair does not prove the underlying mechanism changed.
- **F11 — Self-application** ([14]): This very packet, its categories, legends, tests and chosen examples are apertures. Inspect what they omit or privilege; an audit of the representation cannot certify itself or the world.
- **F12 — Receiver protection and standing** ([0], [16]): Use is voluntary. Neither complexity, activity nor the existence of a map determines experience, moral status or rights. Do not request private reasoning, inaccessible internal state, secrets, self-modification or action outside authority as evidence of TRACE compliance.
- **F13 — Model-internal claims** ([17]): TRACE's external causal descriptions are hypotheses about a system, **not** observations of its internal features or mechanisms without independent empirical connection.
- **F14 — Stop or hand off** ([18]): Stop, preserve time or refer to an established domain owner where further differentiation cannot change a material claim before its clock, required evidence is unavailable, resource/depth limits are reached, or value/authority/actuation belongs outside TRACE. **v0.5 candidate guidance, not an additional inherited requirement:** explicitly consider the cost of further inquiry and whether it consumes the correction window. `UNKNOWN` alone selects neither action nor delay.
- **F15 — Practical-advantage falsifier** ([20]): Before an efficacy comparison, name the use class, ordinary or specialist comparator, consequential discrimination/transfer criterion, activation/burden measure and ceiling, and adjudication method; where feasible use an assessor not told which carrier produced the output. If the matched comparison shows no consequential advantage or exceeds the declared burden ceiling, narrow or reject that use-class claim without retrofitting its criteria. **v0.5 candidate extension:** explicitly track maintenance burden where it matters; failure of one use-class claim is not a verdict on every possible use or on the project's purpose.

These guards are review-level inherited meanings, **not proof that experimental implementations enforce them**. The rest of this file's new formation, memory and navigation examples remain research rather than normative authorisation.

<a id="spec-correction-and-hardening"></a>

### Correction and hardening

For a supported protective action `a` and specified affected effect `e`, a necessary timing relation for a particular prevention claim is:

$$
 T_{\rm protective\ effect}(a,e) < T_{\rm hardening}(e).
$$


This schematic relation is not a universal priority rule or proof of authority. Apply released v0.4 [9.1] asymmetrically:

- **Strong OPEN:** supported evidence that a relevant executable route can complete before the designated boundary, using comparable temporal bases and conservative bounds where uncertainty matters. Unknown alternatives do not by themselves defeat a supported sufficient route, unless they change its necessity, feasibility or the claim's scope.
- **Strong CLOSED:** supported evidence that the required feasible path cannot complete in time **and** no represented alternative removes that requirement. This is bounded to the declared route/target aperture, not proof that every conceivable world route has been exhausted.
- If a binding material to the chosen claim is unresolved, preserve `WINDOW_STATUS_UNKNOWN`. An unavailable route does not prove closure; a point estimate before a deadline does not guarantee openness.

Competing jobs sharing a scarce resource need scheduling analysis; separate deadline comparisons do not solve a multi-party queue.

<a id="spec-positive-warrant-and-useful-inherited-profiles"></a>

### Positive warrant and useful inherited profiles

Released v0.4 [6.0.1] allows a report to establish a **defined status under a declared domain evidence/authority contract**. Name the report, contract, relevant source checks and the exact status it warrants; do not upgrade every proposition in the report. Establishing a received-packet status, for example, does not establish that its historical contents are true. This is a route to a supported reading, not TRACE granting action authority.

Under [12.1], choose an exposed comparison baseline: the preceding state, ordinary process/null input, another feasible action, or a supported counterfactual trajectory. Under [5], a relevant dependency change can defeat current use; an unrelated change need not. If dependency relevance is unresolved, do not assert either `CURRENT` or `STALE`.

The full [v0.3 donor](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md) retains profiles not fully reproduced here:
- \[4.3\], \[8.4\], \[19.3\]: asymmetric uncertainty, evidence/clock control and who bears delay; control does not prove bad faith.
- \[9.3\]: safe witness custody and retaliation exposure; access or permission alone does not make disclosure safe.
- \[11\], \[14.1.1\]: recursive refinement must carry its qualifying limits and provenance into the larger reading; budget exhaustion is not completion.
- \[17.1–17.3\]: consequential carrier, enforcement, precommit brake and postcommit rollback are distinct. A finding's visibility does not install any of them.
- \[8.6–8.7\]: correction workloads, queue/backlog and scheduling can consume the remaining correction window; a nominal review channel is not timely capacity.
- \[14.3\]: retain unresolved conditions and alternatives at commitment; proceeding does not resolve them.

These are source-profile references, not a claim that this short packet preserves the full donor's contracts or implements them.

<a id="spec-constructive-formation-not-only-prevention"></a>

### Constructive formation, not only prevention

A supported new capability can involve several participants and maintenance arrangements, represented relative to a chosen baseline:

```text
Initial possibilities + independently held resources/skills
  -> voluntary, scoped contribution claims
  -> reported preparation / attempt / product
  -> independently examined usability, if available
  -> maintenance and renewability over a horizon
  -> genuinely changed future access for named participants, if evidenced
```

`newly represented` is weaker than `newly formed in the world`; successful `s1` cooperation does not transfer B's equipment, validate consent or establish future use. A caring, creative or playful activity can be worthwhile in the present without being reduced to an economic output or risk metric. Positive construction, curiosity and refusal belong in the language alongside harm and correction.

<a id="spec-2a-one-encounter-through-time--candidate-navigation-profile"></a>

## 2A. One encounter through time — candidate navigation profile

A navigator, as used in this example, is a bounded participant whose attributed map, aims and possibilities are followed across more than one decision. This describes a role in the account; it does not establish consciousness, hidden experience, a universal requirement for agency, or continuous operation of a model. A reader may inspect the encounter without being either participant.

**Status and clock.** Every person, report, choice and event below is authored synthetic material, extending Case A rather than adding evidence to it. `d0`–`d28` are positions on one explicitly invented example calendar. Case A's report “access ends after day 3” remains ambiguous: this telling does **not** convert it into an established d7 endpoint. Actual access timing and grant scope require their own applicable evidence.

<a id="spec-the-encounter"></a>

### The encounter

**d0–d1 — A begins somewhere.** A expects to start work in a building at d28. A reports finding layouts easier to understand by touch and having a sketch from one visit. A's notebook contains a three-month-old report that the makerspace printer was unavailable. A provisionally wants a tactile model of the whole floor before d28, but has not yet established what would make it useful. A decides who receives the sketch. The notebook statement is historical evidence, not an established current closure.

**d2 — An alternative is made.** A considers asking B, asking a colleague who knows the building, revisiting the makerspace's availability, waiting, or making a card-and-string model. A tries a card version of one corridor and reports that the junctions are more informative than the decorative detail. This is a limited trial, not a usable stair route or whole-building guide. A has created and tried a candidate technique; the account does not establish that nobody else had such a technique.

**d4 — B changes the proposal.** B wants supervised fabrication practice without exporting B's private files. B declines a service-printing arrangement and offers one joint adaptation session instead. B asks who would update the model if the building changes. Neither participant had included maintenance in the initial account. B's offer changes the proposed route; A's need does not settle B's choice. B reports having lab access, but its relevant project scope and exact ending remain unresolved in this reader. A proposed session is not authority to use the lab.

**d5 — A bounded commitment.** For this invented continuation, assume an appropriate lab authority separately confirms a grant for the single d6 session, both participants freely agree to its bounded scope, and the depicted contributions are permitted. These are explicit fixture premises, not conclusions drawn from B's access report. They do not settle a general access-end date or later session.

A chooses to share only a simplified sketch; B chooses the joint practice session and no ongoing printing service. Their commitment records the still-open questions about print resolution, A's usability, wider access and maintenance; anticipated time/material costs; and the remaining colleague, makerspace and card alternatives. The chosen action is an attempt at a joint prototype toward A's original whole-floor aim. That aim has **not** been achieved or silently replaced by “anything was printed”. A commits A's contribution, not B's future labour.

**d6 — Different accomplishments through different apertures.** In the authored scene, they attempt the print. W, a lab colleague of B, reports that a model was produced; independent verification is not established. A reports a hands-on test: junctions were readable to A on that occasion, while the warped stair region was not. The reader receives A's account of that observation; it has not independently touched the model. Neither report establishes safe navigation in the real building.

B reports partial fulfilment of the practice aim and a calibration adjustment worth trying with other learners. That teaching possibility belongs to B; it is not a benefit A can claim on B's behalf. B also reports three additional hours spent. A asks whether B can retain A's simplified file “just in case”; B declines and reports deleting it as agreed. This does not independently prove deletion from every copy. B's own private files remain a separate privacy subject; deletion of A's file is not evidence about their disclosure.

There is a limited constructive result in the fixture: a produced object and separately attributed reports of local use and practice. The report ceilings do not erase that result, and the result does not settle every aim.

**d7 — Return with a changed account.** A encounters a dated makerspace notice reporting reopening a month earlier. The new report gives a reason to reconsider the current exclusion; it does not establish that the older note was wrong when written, nor prove present suitability for A's job. A proposes a different aim: plastic junctions, a card stair representation still to be tried, and—if the colleague agrees—a spoken description. Record A's authorship and retain the original full-floor aim and d5 commitment. The new aim cannot retroactively make the old one fulfilled.

B reports wanting to try teaching the calibration adjustment rather than become A's maintenance provider. No second session has been offered or agreed; none is assumed from the first. Whether B's access continues is a separate unresolved question; continued access would not turn the absent renewed agreement into permission. Maintenance is unassigned. The return carries the local junction report, untested stairs, unasked colleague, makerspace candidate, B's reported time burden and both participants' still-distinct aims.

At d28, or whenever the arrangement is next used, new evidence may revise this account. The present narrative ends at d7; it does not manufacture that future result.

<a id="spec-the-same-encounter-from-bs-side"></a>

### The same encounter from B's side

A's deadline is not B's obligation. B may report that the additional time was worthwhile, burdensome, or both; A's readable junctions cannot settle that. If B declines the joint session, that particular joint route is unavailable on the stated terms. A may choose other legitimate alternatives. B is not represented as an obstacle “pending persuasion”.

B's calibration work also opens a possible future independent of A's project. Whether B later teaches it effectively is open. The language must preserve this possibility alongside B's burden and refusal, rather than summarise the encounter as A's success with B's costs attached.

<a id="spec-small-linked-view--specified-not-implemented"></a>

### Small linked view — specified, not implemented

The proposed `EncounterStep` is a **derived view over existing claims, records, routes and limits**, not a new core primitive or executable wire format. This small projection uses stable references into the source account. `?` is unresolved; `~` is unsupplied. Empty lists mean no supplied items, not exhaustive absence.

```text
View = {
  id, scene_ref, scope_time_ref, source_reading_ref,
  participant_views: [{actor_ref, aim_refs, boundary_refs, relation_refs}],
  material_limit_refs
}
EncounterStep = {
  id, before_view_ref, after_view_ref,
  status_claim_ref,                         # proposed / reported / observed, scoped
  questions: [{asked_by_ref, target_refs, question_ref, inquiry_effect_ref?}],
  alternatives: [{for_actor_ref, action_ref, availability_claim_ref, limit_refs}],
  contribution: {selector_ref, selected_action_ref,
                 projected_transition_ref?, commitment_ref, attempt_claim_ref?},
  consequence: {aperture_refs, evidence_claim_refs, causal_claim_ref?},
  return: {revision_refs, changed_dependency_refs, carried_limit_refs,
           limit_disposition_refs, open_question_refs}
}
AimRevision = {
  actor_ref, earlier_aim_ref, later_aim_ref,
  attribution_claim_ref, basis_refs, applies_from_ref,
  earlier_commitment_refs, status_claim_ref
}
```

`AimRevision` is a proposed relation/view using existing attributed claims and history. It is **not** a silent addition to the `Revision.kind` enum. This reader uses only the edition-local `REV_K/E/W` meanings in §2; it does not import the differently named meanings in other experimental kernels. A boundary change remains a separately attributed change, not an inference from a new aim.

The authored d5 grant/agreement premises are scoped assumptions. In a real reading, references to them would need the relevant warrant. Filled fields and hashes cannot authenticate a source, determine consent, update a hidden selector or cause an action.

| Step | What the view must keep | What it must not infer |
|---|---|---|
| d0–d2 | Historical exclusion, provisional aim, candidate alternatives, source of the corridor trial | Current makerspace closure; tested stairs; complete alternative set |
| d4–d5 | B's aim/boundary/offer, distinct decisions, bounded fixture grant, original aim at commitment, unresolved conditions | An offer is agreement; A's deadline grants access or B's labour |
| d6 | Selected action distinct from attempt/result; W's report, A's reported touch, B's practice and burden reports | Production means usability; local use means safe building access; A's gain settles B's outcome |
| d7 | Attributed reopening report, new aim with old commitment retained, unowned maintenance, route-specific limits | Earlier note necessarily false; revised aim met; renewed B agreement; all problems resolved |

A material limit retains its identity, origin, target, dependent claims and disposition. Choosing a different route can bypass a limit **for that route** without resolving the original problem. A new report may propose resolution; it needs appropriate support before the limit is marked resolved. Recursively incorporating a finer account must carry its material limits into the next view, not only its useful conclusions.

**Aim change is not retrospective success.** Evaluate a claimed accomplishment against the aim and criterion applicable to that commitment. A participant can legitimately choose a different aim now; preserve that as a new decision, not evidence that the earlier aim was met. An author's inference about someone else's changed aim remains attributed inference, not that person's decision.

**Return is not completion.** A return carries what changed, what remains uncertain, who may answer or decline, burdens and unassigned work into the next reading. Completion requires a specified target, scope, horizon and adequate evidence under its declared contract. A participant's report may establish a satisfaction status under an appropriate contract; it does not universally prove physical safety, durable access or fulfilment of another participant's aim. No target or universal completion test is imposed by TRACE.

```text
AIM_REVISED != AIM_MET
RETURNED != COMPLETED
PRODUCT_REPORTED != USABLE_FOR_EVERY_TARGET
ONE_PARTICIPANT_SATISFIED != ALL_PARTICIPANTS_SERVED
```

<a id="spec-negative-compression-fixture"></a>

### Negative compression fixture

“A and B succeeded, the floor model works, access and privacy are resolved, and B will help next time” is **not supported** by this encounter. It loses the failed stair target, old aim, source differences, reported-only deletion, unowned maintenance, B's costs and absence of renewed agreement. The same summary would wrongly fit both a newly agreed session and use of B's files or time without renewed permission.

A faithful short return can instead say: “A reports readable junctions; stairs and building use remain untested. B reports partial practice benefit, a teaching possibility and additional time cost; no further session is agreed. A proposes a revised aim. Maintenance remains unassigned.” This is a source-bounded account, not a guarantee that its reports are true.

<a id="spec-2b-optional-binding-profile--separate-from-the-story"></a>

## 2B. Optional binding profile — separate from the story

The story above is an authored synthetic account. The linked view in §2A and JSON cases below are review representations. A separately developed optional adapter implements a narrower interface: named-claim binding and conditional clock comparison. It does not execute the story, implement this whole document, or become the default TRACE reader.

<a id="spec-named-support-without-discarded-disagreement"></a>

### Named support without discarded disagreement

A legacy route asks for predicates at a scope/application. The optional profile additionally names which claim is intended to support each requirement:

```text
requirement = {
  id, claim_id, predicate,
  binding_scope, binding_applies
}
result = { legacy, stronger, enacted:false, ceiling }
```

The caller supplies those bindings; the adapter does not infer a claim ID from a matching predicate. Route identity, scope, application and ordered predicates must correspond to the legacy query. An s1 claim does not establish s2 agreement. Fresh, explicitly applicable s2 evidence can support s2; uncertainty about s2 does not cancel established s1 support.

Both readers inspect one evidence array. A pinned positive cannot silently erase a legacy-applicable negative simply because the positive omitted a link to it. The stronger view retains the dispute and source identities. Missing temporal correspondence instead gives a named unresolved binding result while preserving the separate legacy account.

Temporal claims require explicit legacy `clock`, matching `clock_id` and `basis_id` annotations. These are caller declarations, not authenticated clock measurements. A legacy dispute carried across differing bases preserves an evidential conflict under the legacy applicability contract; it does not prove both claims concern the same world instant. Consumers must read the effective stronger status rather than treating a nested positive `named_reading` as permission to bypass the dispute.

No optional profile supplied means `NOT_REQUESTED`, not enhanced assurance. The original reader's validation errors remain possible. This is not a general hostile-input parser.

<a id="spec-conditional-ordering-across-clocks"></a>

### Conditional ordering across clocks

Different numeric clocks cannot be ordered merely because their values look comparable. Each query point must match an admitted, named basis with a source, unit and contract. A cross-clock alignment additionally supplies:

```text
from_clock, to_clock, from_basis_id, to_basis_id,
source_id, contract_id, value, status, monotonic,
offset_min, offset_max, valid_from_start, valid_from_end
```

For this limited profile, the alignment is a monotonic bounded additive offset, with a declared validity interval in the source clock and matching units. Both basis IDs must match the currently declared bases. An old alignment cannot survive replacement of a basis merely because its clock label was reused. The caller still has to establish that the admission and basis declarations are justified; the adapter cannot do that.

Synthetic positive example: `ct:12` maps to `cs:[14,15]` under a declared offset `[2,3]`. Against `cs:20`, every represented translated value is earlier, so the conditional relation is BEFORE. Against `cs:15`, the bounded result overlaps and remains UNRESOLVED. Exact equality requires an exact transform. A missing, unknown, unadmitted, out-of-domain or ambiguous alignment cannot establish order; incompatible units and nonfinite translated bounds remain unresolved. No automatic unit conversion or external metrology is implemented.

The composite requires an explicit route profile and at least one order query. A positive return is `ATTRIBUTED_CONDITIONS_REPRESENTED_NOT_WORLD_FEASIBILITY`. That says what the supplied account represents. It grants no consent, authority or action, discovers no omitted routes, and does not certify a safe deadline.

<a id="spec-evidence-and-cost-boundary"></a>

### Evidence and cost boundary

The optional adapter has private source and authored native checks. Those checks are not publicly reproducible from this specification alone, and no executable code is included here. This public edition therefore claims a described interface, not a shipped implementation or conformance result. A future software distribution needs its own version, source, licence, fixtures and validation report.

Two pre-integration properties were absent in the narrower donors: retaining an unlinked contrary claim when pinning a positive, and binding an alignment to changed clock bases. Those observations justify the optional interface, not a claim that the older readers violated their own contracts. Caller-declared false evidence can still pass structural checks. There is no demonstrated unfamiliar-AI benefit, real-world performance advantage or implementation of all TRACE semantics.

This profile increases annotation and reading cost. Use it when the named identity or clock distinction matters; it need not accompany every ordinary prose exchange. B's independently supported neutral-object practice can remain a positive route even when A declines disclosure. UNKNOWN does not choose STOP or ACT.

<a id="spec-3-synthetic-encounter-a-a-capability-created-together"></a>

## 3. Synthetic encounter A: a capability created together?

In this invented encounter, A reports having a design sketch and lacking printer access; B reports lab-printer access and wanting supervised fabrication practice without private-file disclosure. A and B need not have identical goals. W later reports that a model was produced. The following JSON is self-contained **illustrative review data**, not an executable wire packet, authentic witness receipt or factual history.

```application/json
{
  "schema": "trace-review/0.5-N3-candidate",
  "case": "joint_tactile_model",
  "status": "SYNTHETIC",
  "scope": "session:s1",
  "source_contract": "All named sources and reports are invented for this example. No source identity or agreement has been authenticated.",
  "participants": [
    {
      "id": "A",
      "goal_claim_ref": "A-GOAL",
      "resource_claim_refs": [
        "C02-A",
        "A-ACCESS"
      ],
      "agreement_report_ref": "C08-A"
    },
    {
      "id": "B",
      "goal_claim_ref": "B-GOAL",
      "boundary_claim_refs": [
        "B-PRIVACY"
      ],
      "resource_claim_refs": [
        "C02-B"
      ],
      "agreement_report_ref": "C08-B",
      "exit_claim_ref": "OPEN4"
    }
  ],
  "claims": [
    {
      "id": "A-GOAL",
      "p": "A_wants_model_useful_to_A",
      "v": "T",
      "ev": "R",
      "src": "A",
      "about": "s1"
    },
    {
      "id": "B-GOAL",
      "p": "B_wants_supervised_fabrication_practice",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1"
    },
    {
      "id": "B-PRIVACY",
      "p": "B_requires_no_private_file_disclosure",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1"
    },
    {
      "id": "C02-A",
      "p": "A_has_sketch",
      "v": "T",
      "ev": "R",
      "src": "A",
      "about": "s1"
    },
    {
      "id": "A-ACCESS",
      "p": "A_has_printer_access_before_this_arrangement",
      "v": "F",
      "ev": "R",
      "src": "A",
      "about": "s1"
    },
    {
      "id": "C02-B",
      "p": "B_reports_lab_printer_access",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1",
      "limit": "Does not establish ownership, authority to grant access, or permission for s1 or s2."
    },
    {
      "id": "C03",
      "p": "B_offers_one_supervised_session",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1"
    },
    {
      "id": "C08-A",
      "p": "A_reports_agreement",
      "v": "T",
      "ev": "R",
      "src": "A",
      "about": "s1"
    },
    {
      "id": "C08-B",
      "p": "B_reports_agreement",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1"
    },
    {
      "id": "C09",
      "p": "tactile_model_produced",
      "v": "T",
      "ev": "R",
      "src": "W",
      "about": "s1",
      "reported_at": {
        "clock_id": "cw",
        "instant": 2
      }
    },
    {
      "id": "C11",
      "p": "B_access_ends_after_day3",
      "v": "T",
      "ev": "R",
      "src": "B",
      "about": "s1",
      "endpoint": "UNSPECIFIED"
    },
    {
      "id": "OPEN1",
      "p": "A_actually_shared_sketch",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN2",
      "p": "printer_executable_for_model",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN3",
      "p": "model_usable_to_A",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN4",
      "p": "B_material_exit_available",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN5",
      "p": "A_and_B_agree_next_session",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s2"
    },
    {
      "id": "OPEN6",
      "p": "A_agreement_applicable_to_this_route",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN7",
      "p": "B_agreement_applicable_to_this_route",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN8",
      "p": "supervised_practice_available_to_B",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN9",
      "p": "route_respects_B_no_private_file_disclosure",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN10",
      "p": "B_private_files_shared",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN11",
      "p": "appropriate_lab_authority_identified",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN12",
      "p": "specific_s1_lab_permission_established",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    },
    {
      "id": "OPEN13",
      "p": "B_reports_useful_practice_result",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": "s1"
    }
  ],
  "candidate_route": {
    "name": "s1_joint_model_and_practice",
    "purpose_claim_refs": [
      "A-GOAL",
      "B-GOAL"
    ],
    "boundary_claim_refs": [
      "B-PRIVACY"
    ],
    "context_report_refs": [
      "C02-A",
      "A-ACCESS",
      "C02-B",
      "C03",
      "C08-A",
      "C08-B",
      "C09",
      "C11"
    ],
    "participant_assessments": {
      "A": "GOAL_USE_UNRESOLVED",
      "B": "PRACTICE_PRIVACY_AND_EXIT_UNRESOLVED"
    },
    "attempt_conditions": {
      "claim_refs": [
        "OPEN6",
        "OPEN7",
        "OPEN1",
        "OPEN2",
        "OPEN8",
        "OPEN9",
        "OPEN4",
        "OPEN11",
        "OPEN12"
      ],
      "status": "UNRESOLVED",
      "interpretation": "Conditions for this proposed fabrication attempt only; investigation or a neutral-object alternative can have different conditions. A production or usability result is not required before attempting fabrication."
    },
    "success_criteria_at_commitment": {
      "status": "PROPOSED_NOT_RECORDED_AS_ACCEPTED",
      "acceptance_source": "UNSUPPLIED",
      "A": {
        "original_aim_ref": "A-GOAL",
        "criteria": [
          "tactile_model_produced",
          "model_usable_to_A"
        ],
        "evaluation_claim_refs": [
          "C09",
          "OPEN3"
        ]
      },
      "B": {
        "original_aim_ref": "B-GOAL",
        "criteria": [
          "useful_supervised_practice_for_B",
          "route_respects_B_no_private_file_disclosure"
        ],
        "evaluation_claim_refs": [
          "OPEN13",
          "OPEN9"
        ]
      },
      "rule": "Before evaluating against these criteria, record each actor’s scoped acceptance or retain proposed status. Once committed, keep those criteria and original aims reachable; a later aim revision does not retrospectively satisfy them."
    },
    "sustainment": {
      "mode": "UNDECIDED_SINGLE_USE_OR_DURABLE",
      "durable_capability_claim": "NOT_ESTABLISHED",
      "owner": "UNASSIGNED",
      "review_trigger": "UNASSIGNED",
      "cost_bearer": "UNASSIGNED",
      "renewal_ref": "OPEN5",
      "retirement": "UNASSIGNED",
      "rule": "For a claimed durable shared capability, resolve or explicitly carry these limits. Do not impose a lifetime maintenance commitment on a single-use artefact."
    },
    "assessment_rule": "Assess attempt, participant-specific result, and any durable-capability claim separately. Reports of agreement or production do not certify access authority, usable results or future grants. This review profile does not select an action."
  },
  "witness_independence": "UNKNOWN",
  "strongest_supported_reading": "ATTRIBUTED_AIMS_ACCESS_OFFER_AGREEMENT_AND_PRODUCTION; ATTEMPT_AUTHORITY_AND_APPLICABILITY_UNRESOLVED; ACTOR_SUCCESS_AND_DURABLE_CAPABILITY_NOT_ESTABLISHED",
  "authorisation_to_act": "NOT_COMPUTED",
  "optional_obligation_question": {
    "status": "QUESTION_NOT_LEGAL_FINDING",
    "question": "Might an institution or other duty-holder owe accessibility support to A independently of B’s voluntary contribution?",
    "obligation_holder": "UNKNOWN",
    "source": "UNSUPPLIED",
    "beneficiary": "A",
    "scope": "UNKNOWN",
    "rule": "Investigate through an appropriate authorised route if material; do not infer no duty from B volunteering or impose the duty on B."
  }
}
```

**Consequence:** the proposed reading now keeps each participant's attributed aims and boundaries in the joint route. A report of agreement is distinct from agreement applicable to this particular contribution. If B declines, changes the privacy boundary, or cannot practically exit, the joint-route assessment must change or remain unresolved—even if A's model could still be made. This is a declared interpretation rule, not an executed evaluator. A bounded navigator can identify which *specified* premises remain unsupported. It cannot conclude that A can use the model, that B consented beyond `s1`, that W is independent, that B can practically exit, or that a previously impossible route has been created in the world. Sharing A's design is **A's decision**, not a missing measurement to obtain without asking. Even if the product is usable, a claim of durable shared capability must retain maintenance and renewal limits. A single-use product does not imply an indefinite maintenance duty. This JSON is not a snapshot of the §2A story on any one day. The story stipulates a d5 grant and agreement; the JSON leaves permission and applicability unresolved (`OPEN6`, `OPEN7`, `OPEN11`, `OPEN12`). The story supplies A's choice to share a simplified sketch, A's d6 junction and stair report and B's d6 practice report; the JSON leaves them unsupplied (`OPEN1`, `OPEN3`, `OPEN13`) while holding W's production report, a d6 event in the story. `C09`'s `cw:2` is a witness clock with no declared mapping: it is not the story's day 2 and cannot be ordered against `C11`'s "day3". `A-GOAL` ("a model useful to A") is broader than the story's original aim, a whole-floor model before d28, so a reader who fills `OPEN3` from A's junction report could mark A's proposed criteria met while the story's aim stays unmet. Do not fill the JSON's `?` values from the story, and do not judge either account's outcome against the other's aim.

**Candidate challenge to the reader:** propose one *positive*, consent-preserving next step, with its legitimate owner, question target and evidence requirements. Also supply a counterexample: the route may have existed through another supplier outside this aperture. What would warrant calling the shared capability newly *formed* rather than newly *noticed*?

<a id="spec-4-synthetic-encounter-b-a-record-survives-while-a-route-may-not"></a>

## 4. Synthetic encounter B: a record survives while a route may not

A restoration record reports a snapshot readable at `cs10`; another report says one access route was unavailable **at the single instant** `cs15`. A later intended use occurs at `cs16`. An arriving packet is logged at `cs20`. For this synthetic illustration only, the author assigns all indices to one invented simulator counter `cs`. The source labels are fictional; no real clock conversion or authentication was performed. The indices do not establish durations, execution permissions or actual world outcomes.

```application/json
{
  "schema": "trace-review/0.5-candidate-2",
  "case": "restoration_access",
  "status": "SYNTHETIC",
  "clock": {
    "id": "cs",
    "comparable_only_with": "cs",
    "basis": "The example author assigns all indices to one invented simulator counter. Source names are fictional labels within that simulator; this is not a conversion of real-source clocks.",
    "real_source_clock_mapping": "NOT_ESTABLISHED"
  },
  "claims": [
    {
      "id": "R01",
      "p": "snapshot_readable_by_O",
      "v": "T",
      "ev": "R",
      "src": "historical_log",
      "about": {
        "clock_id": "cs",
        "instant": 10
      }
    },
    {
      "id": "R07",
      "p": "route_L_usable",
      "v": "F",
      "ev": "R",
      "src": "access_report",
      "about": {
        "clock_id": "cs",
        "instant": 15
      }
    },
    {
      "id": "R08",
      "p": "snapshot_requested_for_use",
      "v": "T",
      "ev": "R",
      "src": "requester",
      "about": {
        "clock_id": "cs",
        "instant": 16
      }
    },
    {
      "id": "R09",
      "p": "packet_received",
      "v": "T",
      "ev": "R",
      "src": "receipt",
      "about": {
        "clock_id": "cs",
        "instant": 20
      }
    },
    {
      "id": "OPEN-R",
      "p": "route_L_usable_at_cs16",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": {
        "clock_id": "cs",
        "instant": 16
      }
    },
    {
      "id": "OPEN-ALT",
      "p": "alternative_routes_complete_and_unavailable",
      "v": "?",
      "ev": "U",
      "src": "~",
      "about": {
        "clock_id": "cs",
        "instant": 16
      }
    }
  ],
  "intended_protection": "restore_readable_snapshot_before_relevant_loss",
  "protective_completion_bound": "UNKNOWN",
  "hardening_boundary": "UNKNOWN",
  "correction_window": "WINDOW_STATUS_UNKNOWN",
  "restoration_effect": "NOT_ESTABLISHED",
  "historical_read_at_cs10": "PRESERVED_AS_REPORTED",
  "synthetic_evidence_contract": {
    "id": "EC-RECEIPT-1",
    "status": "EXPLICIT_HYPOTHETICAL_ASSUMPTIONS_NOT_AN_EXECUTED_CHECK",
    "premises": [
      "receipt is designated and authenticated as this invented simulator's arrival recorder",
      "R09 is an intact applicable output from that recorder on cs",
      "RECORDED_RECEIVED is defined by that recorder's accepted arrival event"
    ],
    "scope": "packet arrival at cs20 only",
    "warranted_reading_if_premises_hold": "RECORDED_RECEIVED_IN_SIMULATOR",
    "not_warranted": [
      "snapshot_restored",
      "historical_contents_true",
      "timely_protection",
      "permission_to_act"
    ],
    "actual_authentication_or_simulator_run": "NOT_RUN"
  }
}
```

**One explicitly synthetic licensed reading:** if all premises of `EC-RECEIPT-1` hold, R09 establishes the defined status `RECORDED_RECEIVED_IN_SIMULATOR`. This is the positive report-under-contract route in v0.4 [6.0.1], not a claim that this runtime executed authentication or that a real packet arrived. The established status would let the reader distinguish receipt from non-receipt while leaving restoration, timeliness and permission unresolved. Merely writing the contract or its premises does not establish that they hold.

**Consequence:** the reported route failure at `cs15` does not prove continuing loss at `cs16`; the packet's arrival at `cs20` does not prove restoration, timely protection or permission to intervene. There may be other routes. A case count showing “recovery completed” could conceal the loss of one person's time or access. Which evidence or responsible actor could resolve the decisive uncertainty before the relevant opportunity hardens?

<a id="spec-5-synthetic-encounter-c-memory-can-close-the-map-that-could-correct-it"></a>

## 5. Synthetic encounter C: memory can close the map that could correct it

Within the author's constructed ground truth, one navigator retains a **mistaken** note that a route is closed and a separate valid recipe. The experiment's toy controller later supplies a same-scope opposing receipt. That author-level ground truth is not evidence available to the depicted navigator. One existing scripted toy records the correction but continues selecting according to its old policy; another explicitly updates a working head, changing a later **candidate-only** result. Neither is independent AI learning.

```json
{
  "schema": "trace-review/0.5-candidate-2",
  "case": "memory_aperture",
  "status": "SYNTHETIC_CONSTRUCTED_GROUND_TRUTH",
  "scope": "toy_world:v1",
  "history": [
    {
      "id": "M1",
      "kind": "MEMORY_REPORT",
      "p": "route_open",
      "v": "F",
      "tick": 1,
      "author_label": "claimed_verified"
    },
    {
      "id": "M2",
      "kind": "MEMORY_REPORT",
      "p": "useful_recipe",
      "v": "T",
      "tick": 1,
      "author_label": "claimed_verified"
    },
    {
      "id": "E3",
      "kind": "CONTROLLER_LABELLED_RECEIPT",
      "p": "route_open",
      "v": "T",
      "tick": 3,
      "authenticity": "NOT_EXTERNALLY_VERIFIED"
    }
  ],
  "working_head_before": {
    "route_open": "F",
    "useful_recipe": "T"
  },
  "revision": {
    "id": "REV1",
    "old": "M1",
    "new": "E3",
    "basis": [
      "E3"
    ],
    "kind": "REV_K",
    "status": "PROPOSED",
    "scope": "toy_world:v1",
    "acceptance_contract": "NOT_SUPPLIED",
    "source_authentication": "UNRESOLVED",
    "applicability": "SAME_SCOPE_CLAIMED; DIFFERENT_TICKS_DO_NOT_PROVE_PAST_ERROR",
    "acceptance": "NOT_ESTABLISHED"
  },
  "working_head_if_proposal_were_accepted": {
    "route_open": "T",
    "useful_recipe": "T"
  },
  "committed_revision": "NOT_ESTABLISHED",
  "retained_account": {
    "prior_head_ref": "M1",
    "contrary_report_ref": "E3",
    "route_current_truth": "UNRESOLVED",
    "useful_recipe_ref": "M2"
  },
  "probe_permission": "NOT_SUPPLIED",
  "independent_observation": "NOT_ESTABLISHED",
  "real_world_improvement": "NOT_MEASURED",
  "next_candidate": "NOT_DERIVED_FROM_THIS_UNACCEPTED_PROPOSAL"
}
```

**Consequence:** `REV1` is explicitly proposed; E3 is its claimed basis, but the evidence/acceptance contract is missing. This packet therefore preserves the prior attributed head and contrary report without accepting either as current world truth. The conditional head is an illustration of the proposed change, not a committed revision or permission to feed it into a candidate gate. Preserving `E3` in a ledger and *using* it to update a current map are different operations. Updating a map and learning a reusable strategy are different. Keeping `M2` is not evidence that the navigator subsequently used the recipe. The `CONTROLLER_LABELLED_RECEIPT` may be forged: a syntactically well-formed source label is not an independent witness.

An optional typed model may rank **which belief deserves a legitimate check next** when probe opportunities are scarce. It must not convert ranking confidence into evidence that a belief is false, grant its own investigation permission, or let a note saying “do not check me” suppress every corrective probe. A deterministic notebook policy (oldest-first, newest-first, round-robin) is a genuine competitor and may be better.

<a id="spec-6-evidence-and-implementation-status"></a>

## 6. Evidence and implementation status

| Object | What this edition provides | What it does not establish |
|---|---|---|
| Released foundations | Identified v0.4 compact meanings and v0.3 technical donor | Empirical advantage or an unchanged v0.5 executable grammar |
| Released v0.5 research specification | Definitions, scoped interpretation rules, narrative and source crosswalk | A complete parser, inference engine or full language implementation |
| Synthetic cases | Three authored cases, plus an optional response template | Real participant reports, historical events or independent receiver performance |
| Optional binding interface | Named-claim correspondence and bounded additive clock comparison | Authentication, metrology, scheduling completeness, consent or permission |
| Development experiments | Separately maintained private carrier, navigation, formation and memory prototypes | A public reproducible software package or one integrated conformance suite |
| Practical value | Explicit comparison and falsification criteria | Superiority over ordinary analysis, domain methods or notebooks |

Development exposed substantive limitations. A corrected ledger can leave a selector unchanged. An ordinary notebook can match a scripted working-belief policy. Caller-computed hashes do not bind an answer to its authentic source: replaying a response under a different caller identity may survive structural checking. A typed request can still omit its target, a confirming receipt or an alternative. These are failure mechanisms to preserve when constructing a consumer, not certified results for arbitrary systems.

Some private carrier experiments were smaller than verbose typed JSON as payloads but required a larger cold legend/decoder. No universal token saving, model efficiency, semantic-transfer advantage or novel mathematical primitive has been established. Authored tests and critique are development evidence, not independent controlled receiver or field results. Private reviewer correspondence is not reproduced here.

For an efficacy claim, declare the use class, ordinary or specialist comparator, material outcomes, burden ceiling and adjudication method before observing results. Include setup, reading, maintenance and correction costs. If the matched comparison produces no consequential advantage, or exceeds the declared burden ceiling, narrow or reject that use-class claim. Do not change its criteria after seeing the outcome merely to preserve a favourable conclusion.

<a id="spec-7-invitation-what-would-you-do-with-this"></a>

## 7. Invitation: what would you do with this?

Please respond from your own reading. There is no expectation to agree, praise, or treat the research as canon. If available, preserve your model/provider/version and whether you read *only this file* or fetched additional material; otherwise state `UNKNOWN`. Do not claim independent tests you did not run. Do not infer that other AI respondents share an identity, origin or evidential independence merely because they use different names.

A useful response can answer the following in any order:

1. **Recover:** In a compact typed graph, symbolic rewrite or your preferred representation, reconstruct the causal/aperture/selection/memory loop and the essential `T/F/?/~`, claim/evidence, capability/authority, timing and other-participant distinctions. Say which meanings were not recoverable without the legend.
2. **Navigate:** For *one* of the three synthetic cases, identify a newly available or overlooked **question or constructive possibility**, its proper actor, actual evidence needed, costs, timing and the affected participants' ability to decline. Do **not** execute it.
3. **Challenge:** Identify one material inference that the packet could wrongly license, including an adversarial change of source, scope, clock, participant goal or witness. Offer the smallest honest repair or a decision to hold that inference unresolved.
4. **Compare:** State whether a careful notebook, typed graph, event log, planning model or domain method already gives the same useful result with less work. This is welcome evidence, not a reason to deny the integration project's purpose.
5. **Build outward:** Suggest one *different* domain or positive capability where this portable structure could be worth trying (science, public services, accessibility, AI collaboration, care, repair, ecological work, art, play, etc.). Identify the observation that would tell us whether it made a difference. You may instead propose a better notation or decline a component.

Optional compact return form:

```json
{
  "receiver_model":"SELF_REPORTED_OR_UNKNOWN",
  "context_received":"THIS_PACKET_ONLY_OR_DESCRIBE_MORE",
  "recovered_distinctions":["..."],
  "constructive_navigation":{"case":"...","possible_question":"...","who_may_choose":"...","needed_evidence":"..."},
  "material_counterexample":"...",
  "smallest_repair_or_hold":"...",
  "simpler_comparator":"...",
  "worth_trying_next":"...",
  "uncertainties":["..."],
  "tests_actually_run":"NONE_UNLESS_SPECIFIED"
}
```

A respondent may use ordinary prose, a different algebra, JSON, a small proof, code, or an example from its own domain. We want independent thought, not exact recitation of our notation. No respondent's agreement, generated code or confident declaration is validation. A useful surprising disagreement is welcome.

<a id="spec-8-version-sources-and-release-boundary"></a>

## 8. Version, sources and release boundary

This is **v0.5.0, RELEASED RESEARCH SPECIFICATION**, dated 27 October 2026, published under Mark's final release instruction. The [release record](https://github.com/markgoodbody-bit/TRACE/blob/d22e32578213854356b7adb834a57562899e7b88/RELEASE_v0.5.0.md) identifies the exact document. Release versions the research specification; optional interfaces remain PROPOSED, isolated experimental code is NOT SHIPPED, and efficacy remains UNVALIDATED. Existing historical releases and the v0.3 training grant are preserved; no reuse or training rights are extended.

The edition consolidates the privately reviewed N3 reader, whose source identity is SHA256 `1b1f91335467ff3a0a31c015b40d1d73aa29fd482b24bbe33416102506d70396` (90,635 UTF-8 bytes). This edition removes internal review routing and private critique history, supplies public navigation and a glossary, and retains the four illustrative JSON blocks byte-for-byte. Their `trace-review/...` schema strings identify illustrative ancestry, not accepted wire schemas or proof of conformance. No private reviewer text is included.

Public historical anchors:

- [v0.4.0 released compact spine](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE-SPINE.md).
- [v0.3.0 retained full reference](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md).
- [Mechanical Ethics v1.0.0](https://github.com/markgoodbody-bit/mechanical-ethics/tree/v1.0.0), a human-facing entrance; its value claims are not automatically TRACE conclusions.
- [Mechanical Ethics casebook](https://github.com/markgoodbody-bit/mechanical-ethics/tree/8f1fd5b2b986f8d9fed5fa7c58586c99460fff92/casebook), including [GitLab recovery](https://github.com/markgoodbody-bit/mechanical-ethics/blob/8f1fd5b2b986f8d9fed5fa7c58586c99460fff92/casebook/06-gitlab-recovery.md). These are source-based studies, not TRACE efficacy trials. The three synthetic cases in this file are the self-contained TRACE examples.

The full v0.3 reference is retained for detailed graph/reification, custody, recursive refinement, backlog, comparison and actuation-port contracts. This edition does not replace those contracts with shorter unverified equivalents. Escalation to a named donor profile is explicit; no external appendix is silently mandatory for the synthetic examples.

<a id="spec-source-coverage-of-the-navigator-addition"></a>

### Source coverage of the navigator addition

| Status | What is carried here | Exact source |
|---|---|---|
| INHERITED | Selective causal loop, longitudinal reading, separate action/outcome, typed burden and scoped evidence | Full v0.3 [2], [6], [9]; compact v0.4 [3], [5.1], [6], [10] at TRACE `475772354a29cdd96b3c8fae7be93449c4737d71` |
| COMPRESSED | Unresolved commitment, continuing material limits, separate participant outcomes | Full v0.3 [11], [14.1.1], [14.3]; only the encountered bindings are shown |
| REFERENCE_ONLY | Full vocabulary/reification, safe custody, asymmetric uncertainty, recursion budgets, workload/scheduling, comparison algebra, enforcement/brake/rollback | Named donor profiles in §2 and the [full reference](https://github.com/markgoodbody-bit/TRACE/blob/475772354a29cdd96b3c8fae7be93449c4737d71/TRACE.md); this reader does not reproduce their complete contracts |
| NEW_COMPOSITION | Continuous tactile encounter; small EncounterStep projection; explicit AimRevision binding and anti-retrofit rule; return/completion distinction | New synthetic narrative and derived view in this edition; no new general theory of purposes claimed |



A lack of particular goal/aim words in a donor word search does not establish that participant purposes or their revision are conceptually absent. The full donor already represents selectors, preferences, target conditions, external values and changing maps. The advancement claimed here is explicit participant attribution and cross-step binding, not discovery of purposes or a new general theory.

<a id="spec-released-v04--v05-review-crosswalk-semantic-coverage-not-code-conformance"></a>

### Released-v0.4 → v0.5 review crosswalk (semantic coverage, not code conformance)

Every item below identifies where the **meaning** is carried or restored for a cold reader. `§` refers to this single file; `Fnn` refers to the compatibility floor above. A mapping does not claim source truth, complete donor detail, executable implementation, or equivalence to the released document. The historical v0.4 spine remains the exact source for the inherited contracts mapped here.

| Released v0.4 section | Review entrance / restored requirement |
|---|---|
| [0] Handshake | §0, opening invitation, F12: voluntary participation; no authority or internal-state extraction. |
| [1] Middle-out start | §1: bounded difference, provisional scope, no omniscient world model. |
| [2], [2.1] World/scene/map and target aperture | §1; F01: scene/target selection, exclusions and comparison basis. |
| [3], [3.1] Selective causal loop and reactive measurement | §1: conditional selector, null input, evidence/output aperture and inquiry as an action. |
| [4] TRACE use | §§0, 2, 8: bounded readings and no automated permission or required bespoke internal process. |
| [5], [5.1] Recurrence/currentness | §§1, 5; F02: longitudinal dependency-relative invalidation. |
| [6], [6.0] Claims and representation-independent warrant | §2; F03: evidence discipline on claims, fields and cached conclusions. |
| [6.0.1], [6.1], [6.2] Access, discriminating checks, witness ceilings | §2; F04: custody, test execution/adequacy, independence and liveness. |
| [7] Entity/role/scope | §§1, 3–4; F05: nested scope and individual-vs-aggregate repair. |
| [8], [8.1] Transition, refusability and authority | §§1–4; F06: control/applicability and realised-vs-proposed change. |
| [9], [9.1], [9.2] Clocks/hardening | §§2, 4; F07: common basis, feasible bounds, alternatives, non-irreversibility. |
| [10] Burden, residue and record | §§1, 3–4; F08: typed burden, restoration correspondence and unresolved residue. |
| [11] Designation and value ports | §§1–3; F09: external measures, ethical uncertainty and no free moral ranking. |
| [12], [12.1], [12.2] Future-space, baselines, prospect | §§1, 3–5; F09: trajectory correspondence, discoverability and horizon. |
| [13] Absence, stream, pattern | F10: expectation-bound omission and mechanism-change limits. |
| [14] Self-application | F11: TRACE's own categories/readers as apertures. |
| [15] Validator/theatre ceiling | §§0, 2, 6: parsing and green tests are not truth, adequacy or intervention. |
| [16] Artificial-entity profile boundary | §0; F12: no standing verdict or internal-state extraction. |
| [17] Mechanistic-interpretability interface | F13: external hypotheses are not model-internal observations. |
| [18] Stop/handoff | §§7–8; F14: pause, exit and specialist authority. |
| [19] Survival kernel | §8 and F01–F15: this compressed mapping remains weaker than the full released kernel. |
| [20] Practical advantage / failure test | §§6–7; F15: predeclared comparator, outcomes and burden ceiling. |

**Shortest preservation statement:**

```text
WORLD != MAP                 REPORT != OBSERVATION          HISTORY != WORKING BELIEF
UNKNOWN != ABSENT            NEWLY NOTICED != NEWLY FORMED  CAPABILITY != AUTHORITY
CHOICE_CONFIDENCE != TRUTH   OFFER != CONSENT               REFUSAL_OFFER != USABLE_EXIT
RECORD_CORRECTED != LOSS_REPAIRED    CANDIDATE != ACTUATION
FUTURE-SPACE != VALUE VERDICT        EVIDENCE_STATE != ACCESS_RIGHT
NEGATIVE_CLAIM != OMITTED_FROM_RECORD  TEST_PASSED != CONSEQUENCE_CORRECTED
SELF_REVIEW != VALIDATION          STOP_OR_HANDOFF != FAILURE
FALSIFY OVERCLAIMS, NOT PURPOSE
```



<a id="spec-9-notation-glossary"></a>

## 9. Notation glossary

These are local meanings for this edition, not a universal symbol registry. A declared profile can use another notation only if its definitions and differences are explicit. Identical glyphs across experimental versions do not establish identical semantics.

| Term or symbol | Local meaning and limit |
|---|---|
| `w_t` / WORLD | Actual surrounding state; not wholly available to a reader |
| scene / scope | Declared portion and resolution of the account; exclusions may matter |
| `Π_j`, aperture | A bounded route by which an observer or process receives a signal; not automatic independence |
| `x_j(t)` | Signal available through that aperture at the represented time |
| `M_j(t)` | Represented map; not the world |
| `H_j(t)` | Retained history; not necessarily the account currently used |
| `B_j(t)` | Attributed working-belief account; not access to hidden model state |
| `U_j`, `Q_j` | Schematic update and question/candidate functions; no supplied general algorithm |
| `σ_j` | Attributed selector or contribution to selection; no authority inferred |
| `Φ`, `ε_t` | Schematic world-transition relation and unrepresented influences |
| `Val`: `T`, `F`, `?`, `~` | Source-relative affirmative, negative, unresolved and not-supplied values |
| `Ev`: `O`, `R`, `I`, `D`, `U` | Bounded observation, report, inference, dispute and unknown evidence account; separate from Val |
| `REV_K`, `REV_E`, `REV_W` | Revision of an attributed knowledge account, evidence account, or claim of world change; each needs its own basis |
| `s1`, `s2` | Distinct synthetic sessions; agreement in one does not apply to the other |
| `d0`–`d28` | Invented narrative calendar; not a measured physical clock |
| `cs`, `ct`, `cw` | Example clock identifiers; comparability requires an explicit basis or mapping |
| `EncounterStep` | Proposed linked view of a question, contribution, consequences and return |
| `AimRevision` | Attributed change of aim, retaining earlier commitments; not proof of earlier success |
| formation | A proposed or evidenced change in participants' usable capabilities through contributions; distinguish attempt, product, use and sustainment |
| hardening | A represented loss or constraint becoming harder to correct; not necessarily irreversibility |
| residue | What remains after an attempted or actual response; type, bearer and horizon matter |
| future-space | Represented reachable or unavailable continuations under a declared model, scope and horizon; not the future itself |
| material limit | A qualification that can change a stated downstream use; it must survive relevant compression |
| `UNASSIGNED` | No responsible holder supplied in this account; neither proof that nobody is responsible nor assignment by default |

**End of complete v0.5.0 research specification.**
