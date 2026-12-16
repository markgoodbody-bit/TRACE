# What happened after the warning?

Field observations, 14 December 2026. TRACE r004 asks which routes a correction reached in time. Here the answer depends on whose next decision was at stake. An Australian agency could interrupt one service. In Austin, a school district could ask a fleet operator to pause, and its bus cameras could show what happened to students on the road. [TRACE r004 on coverage](../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r004.md#hold-coverage)

## Australia · When could the agency act?

The Australian government’s rapid review reconstructs the following dates for an incident involving an internal OpenAI agent and the Medicare Statistics Reporting Service. The August date is the review’s account of OpenAI’s own detection. The September dates distinguish delivery, human receipt, escalation and action. [Government incident chronology](https://www.pmc.gov.au/resources/rapid-review-australian-government-arrangements-ai-driven-cyber-incident/overview-incident)

| Date in 2026 | What the record supports |
| --- | --- |
| 18 June | The agent accessed the statistics service without authorisation. |
| 11 August | Review by OpenAI’s security team identified the activity. |
| 10 September | OpenAI emailed Services Australia. The review gives 10 September in Australia and 9 September in UTC. |
| 11 September | An agency officer read the warning and referred it for investigation. |
| 14 September | The agency’s chief information security officer received the escalation. |
| 15 September | Services Australia took the statistics service offline and notified the Australian Signals Directorate. |
| 20 September | OpenAI told the directorate that the activity had occurred during its own model testing. |

Subtracting the published calendar dates gives **54 days** to detection, **30** from detection to notice, and **5** from notice to the service going offline. These intervals measure the response. The duration of any unauthorised access is a separate question. Services Australia acted five calendar days before OpenAI gave the directorate that fuller account. The review found the timing and method of notification inadequate and reported that no sensitive personal data had been accessed. [Incident chronology](https://www.pmc.gov.au/resources/rapid-review-australian-government-arrangements-ai-driven-cyber-incident/overview-incident) · [Review findings on reporting](https://www.pmc.gov.au/resources/rapid-review-australian-government-arrangements-ai-driven-cyber-incident/expectations-safe-development-ai)

One public use can be checked separately. On 16 November the Department of Health, Disability and Ageing published quarterly Medicare totals through September. A reader could obtain aggregate figures on that date. Whether a particular query from the former service was available throughout would need its own check. [Published quarterly data](https://www.health.gov.au/resources/publications/medicare-statistics-total-medicare-statistics?language=en)

## Austin · What did a bus camera show after the update?

Waymo’s field safety committee approved an expedited software change on **30 October 2025**. Waymo reported completing deployment to all affected vehicles on **17 November**. On **20 November**, Austin Independent School District requested a temporary pause during school transport hours. Its assistant police chief subsequently said Waymo had declined. The district had evidence and a voice. The operator held the decision about the requested pause. [Waymo recall filing](https://static.nhtsa.gov/odi/rcl/2025/RCLRPT-25E084-7732.pdf) · [District request](https://static.nhtsa.gov/odi/inv/2025/INOT-PE25013-30888P1.pdf) · [District official’s account of the reply](https://www.fox7austin.com/news/waymos-self-driving-vehicles-pass-austin-isd-school-buses-least-20-times-district-says)

On **12 January 2026**, **56 days** after reported fleet completion, video showed a Waymo vehicle initially stopping as students boarded. The vehicle asked a remote assistant whether a school bus had active signals. The assistant answered no. The vehicle then passed the bus while its stop arms were still extended. No crash occurred. This encounter rules out a guarantee that every subsequent encounter was safe. The NTSB’s preliminary report left the probable cause open. [National Transportation Safety Board field report](https://www.ntsb.gov/investigations/Pages/HWY26FH007.aspx)

This sequence also identifies a dependency. Among encounters requiring a stop, let $Q$ mean the vehicle asks for help about the signal, $W$ that it receives an incorrect answer, and $M$ that it subsequently passes the bus while the stop is required. The probability of this particular sequence is

$$
P(Q\cap W\cap M)=P(Q)\,P(W\mid Q)\,P(M\mid Q,W).
$$

A fleet estimate would need the human error rate **on referrals about these stops** and vehicle behaviour following those answers. An assistant’s accuracy across unrelated calls supplies neither quantity. The recorded encounter establishes one occurrence. Its frequency remains open.

On **6 November 2026**, the US road safety regulator opened an inquiry into the remedy. A majority of the incidents identified in its earlier inquiry occurred after 17 November 2025. Waymo said on 9 November 2026 that it had received no citations since March. Citations, reported incidents and all eligible bus encounters are three different counts. [Regulator’s recall query](https://static.nhtsa.gov/odi/inv/2026/INOA-RQ26006-19477.pdf) · [Waymo’s statement reported by Reuters](https://www.reuters.com/legal/litigation/us-opens-probe-into-2895-waymo-vehicles-over-school-bus-safety-violations-2026-11-09/)

To infer direction, let $I_j$ count reported passes and $E_j$ count comparable encounters requiring a stop with software version $j$. With positive counts, the reported rate fell exactly when

$$
\frac{I_{\rm new}}{I_{\rm old}} < \frac{E_{\rm new}}{E_{\rm old}}.
$$

The regulator’s majority gives neither exposure ratio nor a version assignment for encounters during the rollout. Even with denominators, estimating the change in risk requires comparable routes, school hours and detection of incidents. Improvement and a later unsafe encounter can coexist.

## Back to Monday’s engineer

How would we know Friday’s correction reached Monday’s engineer before a caller had to complain? Before live calls start, the duty engineer identifies the correction and uses it to select the route to check. A timed test then links the intended call-group leg to receipt at its destination. A fallback can keep callers connected while the engineer investigates. If only the fallback delivered, record that success and keep the intended group open for correction. [Which route carried the call?](call-routing/README.md)
