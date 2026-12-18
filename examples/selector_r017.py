"""Check the final command independently of the r016 threshold routines."""
from itertools import product
from functools import lru_cache
import last_light as original

# Index by (mechanism, initial channel). W=0, P=1, E=2.
START = (0, 2, 0, 2)
DRIVES = ('stop','wrap')


def step(s):
    a,b,c,d = s
    return min(2,a+1), min(2,b+1), (c+1)%3, (d+1)%3


@lru_cache(None)
def state(n):
    if n == 0:
        return START
    return step(state(n-1))


@lru_cache(None)
def allow(n, kinds, signal):
    """Final jobs satisfying all compatible worlds for a vetted ferry to A."""
    available = {'W','E','FA'}
    for d in kinds:
        for j, origin in enumerate('WE'):
            if signal is not None and origin != signal:
                continue
            here = 'WPE'[state(n)[d*2+j]]
            works = {here} if here != 'P' else set()
            if d == 1 and signal is None:
                works.add('FA')
            available &= works
    return frozenset(available)


@lru_cache(None)
def complete(n, kinds):
    return all(allow(n,kinds,signal) for signal in ('W','E',None))


@lru_cache(None)
def viable(prefix, spare, drive):
    return any(complete(n,(drive,)) for n in range(prefix,prefix+spare+1))


def possible(duration, at):
    if duration <= 0 or at < 0:
        raise ValueError('positive stroke duration and nonnegative report time required')
    if at > 360:
        # Search a common final command for each possible signal.
        return any(complete(n,(0,1)) for n in range(1+360//duration))
    # A committed stroke may cross the time at which the design is known.
    for pre in range(min(360//duration,(at+duration-1)//duration)+1):
        extra = (360-max(pre*duration,at))//duration
        if viable(pre,extra,0) and viable(pre,extra,1):
            return True
    return False


def verify_motion(position=original.position):
    for n,d,i in product(range(361), range(2), range(2)):
        old = position(DRIVES[d], 'WE'[i], n)
        if old != 'WPE'[state(n)[2*d+i]]:
            raise ValueError(('physical channel',n,DRIVES[d],'WE'[i],old))
    return True


def compare():
    verify_motion()
    k = 0
    for d in range(1,182):
        for t in range(362):
            if possible(d,t) != original.feasible(d,t):
                raise ValueError(('different feasibility',d,t))
            k += 1
    return k


if __name__=='__main__':
    print('Timing pairs checked against actual command intersections:',compare())
    print('Two strokes, initial W, stop, permitted final jobs:', sorted(allow(2,(0,),'W')))
    print('At 120s per stroke, acting selectively on Park needs the report by 240s.')
