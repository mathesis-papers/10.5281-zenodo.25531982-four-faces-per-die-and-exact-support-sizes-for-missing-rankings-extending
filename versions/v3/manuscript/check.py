"""Exact constructions for profiles with X>Z>Y absent. Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

orders = tuple(map(''.join, permutations('XYZ')))


def profile(word, weights):
    indices = [[i for i, c in enumerate(word) if c == j] for j in 'XYZ']
    totals = [sum(weights[i] for i in row) for row in indices]
    assert min(totals) > 0 and min(weights) > 0
    v = dict.fromkeys(orders, 0)
    for draw in product(*indices):
        key = ''.join(word[i] for i in sorted(draw, reverse=True))
        v[key] += prod(weights[i] for i in draw)
    return tuple(F(x, prod(totals)) for x in v.values())


def patterns(v):
    u, zero, w, m, r, z = v
    assert zero == 0 and min(v) >= 0 and sum(v) == 1
    d, q, s = u + r, u + w, r + z
    if min(u - d*q, r - d*s, d*q*s - u*r) < 0:
        return
    if not u*r:
        if not d:
            A, B, C = 'XYZ'
        elif not u:
            A, B, C = 'XZY'
        else:
            A, B, C = 'ZYX'
        l, h, g = [v[orders.index(o)] for o in (B+A+C, B+C+A, C+B+A)]
        yield C+A+C+B+C, (l, 1, h, 1, g)
        if h*l:
            yield A+C+A+B+C, (h/(h+l), h+l, l/(h+l), 1, g)
        if h*g:
            yield C+A+B+C+B, (l, 1, g/(g+h), g+h, h/(g+h))
        return
    t = u/d
    a, b = q/t, s/(1-t)
    yield 'XZYXYZY', (1-a, t, d/a, a, b-d/a, 1-t, 1-b)
    yield 'XZXYXZY', (1-a, t, a-d/b, b, d/b, 1-t, 1-b)
    if a < 1 and d < a*b:
        c = d/b
        f = (a-c)/(1-c)
        yield 'ZXZYXZY', (t*f, 1-c, t*(1-f), b, c, 1-t, 1-b)
    if b < 1 and d < a*b:
        c = d/a
        f = (b-c)/(1-c)
        yield 'XZYXZYZ', (1-a, t, c, a, (1-t)*(1-f), 1-c, (1-t)*f)


def check(v, allowed=None):
    sizes = set()
    fits = False
    for word, weights in patterns(v):
        assert all(sum(p for c, p in zip(word, weights) if c == j) == 1 for j in 'XYZ')
        assert min(weights) >= 0
        word = ''.join(c for c, p in zip(word, weights) if p)
        weights = tuple(filter(bool, weights))
        assert profile(word, weights) == v
        sizes.add(len(word))
        if allowed:
            it = iter(allowed)
            fits |= all(c in it for c in word)
    assert not allowed or fits
    if not sizes:
        return 0
    u, _, w, _, r, z = v
    d, q, s = u + r, u + w, r + z
    n = (4 + (u > d*q) + (r > d*s) + (u*r < d*q*s) if u*r
         else 2 + sum(x > 0 for x in v))
    assert sizes == {n}
    return n


def grid(n):
    counts = [0]*8
    for i, j, k, l in combinations(range(n+4), 4):
        v = tuple(F(m,n) for m in (i,0,j-i-1,k-j-1,l-k-1,n+3-l))
        counts[check(v)] += 1
    print("Grid total, feasible, counts at 3 through 7 faces", sum(counts),
          sum(counts[3:]), counts[3:])


def words():
    for n in range(3, 10):
        count = 0
        for letters in product('XYZ', repeat=n):
            word = ''.join(letters)
            if len(set(word)) < 3 or 'Z' in word[word.index('Y'):word.rindex('X')]:
                continue
            for mass in product((1,2) if n <= 6 else (1,), repeat=n):
                v = profile(word, mass)
                assert check(v, word) <= n
                count += 1
        print("Length", n, "reconstructions", count)


if __name__ == "__main__":
    assert __debug__, "Enable assertions"
    assert check(tuple(F(m,60) for m in (23,0,2,17,10,8))) == 7
    assert not check((F(1,2),0,0,0,0,F(1,2)))
    grid(20)
    words()
