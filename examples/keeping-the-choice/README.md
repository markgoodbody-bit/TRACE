# What can the person still choose?

Jo’s two editions go out automatically. One contains a picture Jo asked to keep private. Each also carries directions for a different group. The desk agreed to send each clear edition. Moving the picture from print to web changes the cancellation. Changing the default from automatic release to waiting for approval changes the control again.

[Working manuscript and derivation](../../editions/0.6.8/TRACE-0.6.8-working-r006.md#effect-comparison) · [Numbered spine](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r006.md#keeping-the-choice) · [What reaches Lin](../../editions/0.6.8/TRACE-0.6.8-AI-SPINE-r006.md#choice-readback)

Run from this directory with Python 3.11 or later and the standard library.

~~~sh
python -B audit.py
python -B -m unittest -q
~~~

The [review](effects.py) takes a set of situations, plans, predicted consequences and commitments. Its caller supplies the evidence, horizon and plans the actor can implement with information available in time. The review keeps breaches and omissions separate. It also reports options each person can use in every continuation or in some continuation. No probability follows from counting rows. No one is contacted and no action is taken.

The [cases](cases.py) illustrate three different repairs.

* For Jo, an observation about which file contains the photo can distinguish two situations. When one switch controls both outlets, even complete information can leave the desk without the means to keep both commitments.
* For Rae, a room and a cart together can make a speaker session possible. The desk can keep a headphone option available whatever answer the engineer gives. Rae decides whether to listen.
* For Lin, the desk undertakes to request a check privately, update Lin at 14:52 and offer each verified visit in time. A verified positive answer can add H4 before the strict 14:55 send cutoff. Tomorrow’s J2 offer stays open until 18:00 today. The comparison with a missed request makes the loss visible. That missed request still breaks the undertaking.

The [tests](test_effects.py) include reversed controls, incomplete evidence, unknown authority, incompatible histories, timing, whole offers and shared support. They also check the reading files from a repository checkout. The [calculation](audit.py) enumerates the 15 partitions of Jo’s four file arrangements and 4,680 switch transitions for one through four independent outlets. These are finite examples. They cannot establish that a reader will notice the right facts or make a better decision.
