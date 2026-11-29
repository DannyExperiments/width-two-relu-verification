"""Cross-check complete planar images against input-parametric activation regions."""
from pathlib import Path
import runpy
from fractions import Fraction as Q
from itertools import product
from random import Random

ZERO = (Q(0), Q(0))
INITIAL = (ZERO, (Q(1), Q(0)))


# Load the same implementation offered by the solver CLI even under Python -I.
solver = runpy.run_path(str(Path(__file__).with_name("solve.py")))
preactivate, canonical, key, clip_image, decide = (solver[name] for name in
    ("preactivate", "canonical", "key", "clip_image", "decide"))


def regions_step(regions, layer):
    """Keep original input intervals and solve each mask by scalar inequalities."""
    out = []
    for left, right, intercept, slope in regions:
        bias = preactivate(layer, intercept)
        grad = tuple(x*slope[0]+y*slope[1] for x,y,_ in layer)
        for mask in product((0,1),repeat=2):
            lo, hi = left, right
            for k,g,b in zip(mask,grad,bias):
                if g == 0:
                    if k != int(b > 0):
                        break
                else:
                    root = -b/g
                    if (g > 0) == bool(k):
                        lo = max(root,lo)
                    else:
                        hi = min(root,hi)
            else:
                if lo <= hi:
                    out.append((lo,hi,tuple(m*b for m,b in zip(mask,bias)),tuple(m*g for m,g in zip(mask,grad))))
    return out


def eval_region(t,b,g):
    return tuple(v+t*w for v,w in zip(b,g))


def check(start, layers):
    a,b = start
    regions = [(Q(0),Q(1),a,tuple(y-x for x,y in zip(a,b)))]
    spans = canonical([start])
    for t, layer in enumerate(layers,1):
        spans = clip_image(spans,layer)
        regions = regions_step(regions,layer)
        oracle = canonical([(eval_region(lo,b,g),eval_region(hi,b,g)) for lo,hi,b,g in regions])
        assert spans==oracle
        assert len({key(a,b) for a,b in spans if a!=b}) <= 1+2*t
        assert len(spans)<=1+2*t*t
    return spans


def main():
    import json
    example = json.loads(Path(__file__).with_name("tent.json").read_text())
    assert decide(example) == (0, 1, True)
    for rel, threshold, answer in [("<", 0, False), (">=", 1, True), ("=", "3/2", False),
                                   ("<=", 0, True), (">", 1, False)]:
        assert decide(dict(example, relation=rel, threshold=threshold)) == (0,1,answer)
    random = Random(491723)
    def frac(): return Q(random.randint(-5,5),random.randint(1,7))
    for k in range(320):
        start=tuple(tuple(frac() for _ in range(2)) for _ in range(2))
        layers=[tuple(tuple(frac() for _ in range(3)) for _ in range(2)) for _ in range(1+k%7)]
        check(start,layers)
    tent=((2,0,0),(2,0,-1)); fold=((1,-2,0),(0,0,0)); zero=((0,0,0),(0,0,0))
    asq=lambda L:tuple(tuple(Q(z) for z in row) for row in L)
    for start,layers in [(INITIAL,[zero]*8),((ZERO,ZERO),[tent,fold]),(INITIAL,[tent,fold]*5),
                         (INITIAL,[((1,0,0),(1,0,0)),((1,-1,0),(-1,1,0))]),(INITIAL,[((0,0,1),(0,0,0)),tent])]:
        check(start,list(map(asq,layers)))
    # Long folding run without materializing exponential activation itineraries.
    spans=canonical([INITIAL])
    for _ in range(300):
        spans=clip_image(clip_image(spans,asq(tent)),asq(fold))
        assert spans==(INITIAL,)
    print('320 seeded rational networks: full planar image agrees with independent input-mask enumeration at every layer.')
    print('Five degenerate/coincident/folded controls and 300 consecutive tent folds passed.')


if __name__ == '__main__':
    main()
