# Which route carried the call?

A synthetic example of how TRACE uses an observation to support a claim about a particular path. The service owner names the test ingress, intended destination, clock and deadline. One incoming test call can have several outgoing legs. H3 is the group being checked. A separate fallback can deliver the same call.

## A shared call identifier admits two histories

| Records with one incoming call identifier | H3 after-rings leg | Fallback leg |
| --- | --- | --- |
| H3 selected a leg and the intended destination recorded a timely arrival | Delivers | No timely delivery |
| H3 selected a leg and the intended destination recorded a timely arrival | No timely delivery | Delivers |

Let $H$ be the observed outgoing legs selected by H3 after the ringing interval. Let $D$ be the legs with a timely receipt at the agreed destination. Write $h\leadsto d$ when $h=d$ or a verified sequence of downstream handoffs connects them within the same test.

$$
\exists h\in H,\ d\in D \quad h\leadsto d
$$

This is the claim that the test reached the destination through H3. Both rows have a member of $H$ and a member of $D$. Only the first supplies the connection. A transfer can give the arriving leg a different identifier. Use handoffs that belong to this test and occurred in order. Combining links from different possible histories can suggest a path that no call took. Retain the fallback while checking the selected H3 leg.

| Evidence available for this probe | H3 delivery by the deadline |
| --- | --- |
| An evidenced path reaches a timely destination receipt | Confirmed, including when other records are unavailable. |
| The relevant paths and receipts are complete through the cutoff and none connects | Excluded for this probe. |
| The transfer link is missing or some relevant receipts are unavailable | Open unless another positive path establishes delivery. |

A fallback receipt can establish service to the test call even while H3 delivery stays open. The reviewer can return the scoped result and retain the detailed trace at its authorised source. The evidence model assumes valid, scoped inputs. Actual record coverage, authority to disclose and the caller’s experience each need their own evidence.

## Run the example

From a checkout containing this directory, run the following with Python 3 and its standard library.

```sh
python3 examples/call-routing/call_group_paths.py
```

The script enumerates 16 two-leg histories. A rule joining an H3 selection to a timely arrival on call identifier alone accepts nine. Seven have an H3 path. Ten further receipt cases cover transfers, the inclusive cutoff, partial evidence and simultaneous delivery. The model also enumerates all 81 completions of four unknown test calls. After two are verified as fallback-only arrivals, service reaches 9–11 of 12 while H3 accounts for 6–8, against eight for both in the first round. The enumeration assigns no probabilities to these histories.

[Source and assertions](call_group_paths.py) · [ME case and the engineer’s handover](https://github.com/markgoodbody-bit/mechanical-ethics/blob/main/casebook/09-which-route-carried-the-call.md) · [TRACE 0.6.8 on compatible routes](https://github.com/markgoodbody-bit/TRACE/blob/bcb34a7fb6309d0c615f232064767ae4c4d7932c/editions/0.6.8/TRACE-0.6.8.md#math-can-the-desk-honour-every-held-place)
