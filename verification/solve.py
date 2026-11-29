"""Exact solver for scalar-output explicitly layered width-two ReLU networks."""
from fractions import Fraction as Q
from collections import defaultdict


def preactivate(layer, point):
    return tuple(ax*point[0] + ay*point[1] + bias for ax, ay, bias in layer)


def mix(a, b, u):
    return tuple(x+(y-x)*u for x, y in zip(a, b))


def key(a, b):
    dx, dy = b[0]-a[0], b[1]-a[1]
    if dx == 0:
        return ('v', a[0])
    slope = dy/dx
    return ('s', slope, a[1]-slope*a[0])


def canonical(spans):
    groups, points = defaultdict(list), set()
    for a, b in spans:
        if a == b:
            points.add(a)
        else:
            groups[key(a,b)].append(tuple(sorted((a,b))))
    lines = []
    for intervals in groups.values():
        first, *rest = sorted(intervals)
        a, b = first
        for c, d in rest:
            if c > b:
                lines.append((a,b)); a, b = c, d
            else:
                b = max(b,d)
        lines.append((a,b))
    isolated = {(p,p) for p in points if not any(a <= p <= b and (p == a or key(a,p) == key(a,b)) for a,b in lines)}
    return tuple(sorted(set(lines) | isolated))


def clip_image(spans, layer):
    output = []
    for a, b in spans:
        left, right = preactivate(layer, a), preactivate(layer, b)
        corners = {Q(0), Q(1)}
        for v, w in zip(left, right):
            if min(v, w)<0<max(v,w):
                corners.add(v/(v-w))
        path = [tuple(max(0,z) for z in mix(left,right,t)) for t in sorted(corners)]
        output.extend(zip(path,path[1:]))
    return canonical(output)



def rat(value):
    if isinstance(value, bool) or not isinstance(value, (str, int)):
        raise ValueError("Use integer or fraction-string coefficients.")
    return Q(value)


def coefficients(values, n):
    if len(values) != n:
        raise ValueError(f"Expected {n} coefficients.")
    return tuple(map(rat, values))


def decide(spec):
    """Return the attained minimum/maximum and truth of output relation to 0."""
    first = [coefficients(row, 2) for row in spec["lift"]]
    if len(first) != 2:
        raise ValueError("The lift must have two rows [slope,bias].")
    start = tuple(b for _, b in first)
    end = tuple(a + b for a, b in first)
    spans = canonical([(start, end)])
    for raw in spec["layers"]:
        layer = tuple(coefficients(row, 3) for row in raw)
        if len(layer) != 2:
            raise ValueError("Each width-two hidden layer must have two rows.")
        spans = clip_image(spans, layer)
    a, b, c = coefficients(spec["readout"], 3)
    values = [a*x+b*y+c for span in spans for x,y in span]
    lo, hi = min(values), max(values)
    threshold = rat(spec["threshold"])
    tests = {"=": lo <= threshold <= hi, "<": lo < threshold,
             "<=": lo <= threshold, ">": hi > threshold, ">=": hi >= threshold}
    return lo, hi, tests[spec["relation"]]


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("network", type=Path)
    args = parser.parse_args()
    lo, hi, answer = decide(json.loads(args.network.read_text()))
    print(f"Attained output interval: [{lo}, {hi}]")
    print(f"Existential predicate: {answer}")
