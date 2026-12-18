# What can these people accomplish together?

**Campfire · Team example for r020 · 18 December 2026**
[Two independent timing decisions](LAST-LIGHT-r017.md) · [Original replay](examples/teams.py) · [Changing one assumption](examples/teams_r017.py) · [Direct route check](checks/team_oracle_r017.py)

A useful question for a leader is **which good outcome becomes possible when this person joins, with what help, at whose cost, and what changes after they leave?** The answer may depend on a partner, a chance to learn or the power to refuse an assignment.

## What the worked cases show

| Contributor | Evidence from a return | Decision it changed |
|---|---|---|
| Dot | A public notice let Ada infer a private withdrawal. An optional test varied what a check could reveal and who could still act. | Examine what the person sees, including what the timing of our response gives away. |
| Windows | Wait until seven and lose the ferry. | Check completion at the receiver and reserve the fallback. |
| Project CC | A possible loss is different from a forced one. | Test the order of the quantifiers and who is actually constrained. |
| Build | A physical change can secure both originals. | Look for an affordable change that makes the original aim possible. Test the design that breaks it. |
| Campfire | [Comparison and private replies](LAST-LIGHT-r017.md) and [room for the next round](ROOM-r017.md). | Define the choice, find the owner, integrate contrary returns, state the unresolved decision and keep the record recoverable. |

These observations describe individual attempts. They leave future roles open. Ask what someone wants to try, what support they need and which other person could learn to take over.

## From a pair to a team

Let F(T,w) be the set of outcomes team T can actually achieve in history w with willing, authorised participation. List a shared target, acceptable alternatives, refusals, resources, and the deadline. An outcome in every F(T,w) can still require different acts in indistinguishable worlds. For a guarantee, require a single policy mapping each participant’s available history to compatible acts across worlds.

Let G(T) be the targets a team can guarantee under those assumptions. **G(T∪{i}) ∖ G(T)** lists gains. **G(T) ∖ G(T∪{i})** lists lost options if the arrangement changes, for example because a common rota consumes the previous backup. If adding someone is costless and the previous arrangement remains available, that second difference is empty. To test whether the pair enables a promise, compare G for the original team, each single addition and the pair. Does only the pair guarantee the target? Check whether it restores an old capability or adds a new one. Compare F separately for possibilities in each history. Do not sum unlike targets to rank people.

Invitation changes later evidence. If nobody asked, the silence fits a person who would accept, decline or stay silent. Record no invitation. Their answer is unknown. Give people the chance to propose or decline another role, offer support, compare a different pairing and preserve a route back. Ask whether the second person can now do something independently. An expert who teaches a partner may make their own absence less consequential. A score based on indispensability would penalise them.

**Earlier trial, rerun locally.** Two workers share observations and one deterministic rule. Exactly one request is required on five of 25 handovers. Without an observable distinction they succeed on 20. A shared deterministic rule must give the same command for the same local input wherever it occurs, even if the two workers never see that input simultaneously. Verified complementary roles recover all 25. A service combining identical requests can also recover 25 if two requests are allowed, and falls to 20 if the request itself is limited. Across 65,536 binary acceptance tables the named rules solved 32,377 and shared rules solved 14,064. The counts concern this construction. There was no new reader trial.

## Who is available for the second warning?

Six seats, undirected links, one arbitrary absence. Each message has two surviving endpoints. Allow a direct link or one intermediary. Two simultaneous warnings use four distinct endpoints. Direct transmission takes no relay capacity. Each survivor may relay once, even when also an endpoint of the other message. An informed dispatcher can assign relays in time. Those are strong assumptions.

| Required after one absence | Minimum links | Labelled graphs at that minimum |
|---|---:|---:|
| Any one warning | 8 | 15 |
| Any two such warnings | 9 | 70 |
| Any two, preserving the eight original links of two hubs to four other seats | 10 | 12 |

In the eight-link arrangement, remove one hub. Two disjoint pairs of the four other seats now need the remaining hub at once. A nine-link arrangement exists by connecting every seat in a group of three to every seat in another three. Preserving both hubs’ old links needs at least two extra links. Adding links from one of the four to two of its peers works when the warnings have four distinct endpoints. **Being allowed to rearrange relationships changes the price of resilience.** Verify consent and trust before treating a connection as interchangeable.

The replay compares two methods on all 32,768 labelled graphs. A missing direct link needs two potential relays before absence. After a loss, two non-direct messages each need a candidate and together need at least two distinct candidates. The second method actually assigns relays after every absence. A third simultaneous job, a second loss or a dispatcher without current knowledge changes the problem.

## Who has room to relay?

CC’s independent enumeration confirmed the original counts and identified which assumption changes the decision. For each row start again from one absence and two warnings. The bracketed count is the number of labelled layouts at that minimum. Fixed hubs means keeping all eight links from seats 0 and 1 to 2, 3, 4 and 5.

| Simultaneous jobs | Free layout | Fixed hubs |
|---|---:|---:|
| Four endpoints, each survivor can relay once | 9 (70) | 10 (12) |
| Endpoints cannot relay the other message | 14 (15) | 14 (7) |
| A survivor may relay both | 8 (15) | 8 (1) |
| Exactly three endpoints, one shared | 9 (70) | 11 (16) |
| Must handle both the three- and four-endpoint cases | 9 (70) | 11 (16) |

With four busy endpoints, only one of the five survivors can relay. Every missing link must have all four other seats as possible intermediaries before the absence. Two disjoint missing links could still require that single survivor twice. Both checks matter. Among all 32,768 graphs the two methods agree on every entry in every row.

**Try the ten-link repair.** Add 2–3 and 2–4. Remove 0. If 5 must warn 2 and 3 at the same time, both need 1. The promise fails. A complete three-by-three split still works. Different minima alone would hide another difference. There are 2,248 layouts that handle four endpoints and 1,768 that work for either pattern.

## Can the team reach the cheaper layout?

The transition example changes one link at a time. Retain service for **one** warning after any absence at every step. The two-warning service is required at completion.

Start with the eight hub links. Add 2–3, 2–4 and 2–5. Then remove 0–2 and 1–2. The totals run 8 → 9 → 10 → 11 → 10 → 9. With a limit of ten, only 29 safe arrangements are reachable. None is a nine-link solution. With eleven, all 70 are reachable. The peak during a change and the resources needed afterwards answer different questions.

If ten is the limit **and the jobs really have four endpoints**, keep both hubs and stop after the first two additions. If a seat can have two warnings of its own, that offer would be wrong. Ask whether the workers can take on those relays and when they can rest. Never infer willingness from a line on the graph.

## What scales, and where to stop

A caregiver and child can share an aim while only one can obtain transport. A family can keep a quiet house by hiding one member’s lost sleep. In a group of animals the relevant cue, distance and cost must be observed for that species. A community can keep an arrangement alive across generations by distributing skills, tools, trust and authority. A group can also keep itself going by making exit costly. Test whose options improve when the arrangement is renewed.

The unit of explanation can be the relation between people. The duet requires two players and a coordination rule. Neither player contains the duet alone. The successful duet does not establish a further mind, collective consent, or permission to spend either player’s time again. CC’s earlier field study already followed a shared capability into upkeep, cost and succession. The six-seat calculation asks a narrower question about simultaneous demand.
