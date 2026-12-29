"""780. Reaching Points"""

PROBLEM = dict(
    num=780,
    slug='reaching-points',
    title='Reaching Points',
    diff='Hard',
    topic='Math',
    spec=r"""
From `(x, y)` you may go to `(x + y, y)` or `(x, x + y)`. Return whether `(tx, ty)` can be reached from `(sx, sy)`.

**Example**
```
(1,1) → (3,5): true
(1,1) → (2,2): false
(1,1) → (1,1): true
```

**Constraints**
* `1 <= sx, sy, tx, ty <= 10^9`
""",
    test=r"""
static ReachingPoints solution;

TEST(examples) {
    expectTrue(solution.reachingPoints(1, 1, 3, 5));
    expectFalse(solution.reachingPoints(1, 1, 2, 2));
    expectTrue(solution.reachingPoints(1, 1, 1, 1));
    expectTrue(solution.reachingPoints(3, 3, 12, 9));
    expectFalse(solution.reachingPoints(9, 5, 12, 8));
    expectTrue(solution.reachingPoints(1, 2, 999, 2));
}
""",
    versions=[
        dict(
            name='Search forwards',
            idea='Try both moves from the start and stop when a coordinate gets too large.',
            approach=r"""
**Depth-first search.** Each point has two successors. Branches end once a coordinate passes the target.

* Time: **O(2^(tx + ty))** — two choices per move in the worst case.
* Space: **O(tx + ty)** — recursion depth.
""",
            code=r"""
class ReachingPoints {
public:
    bool reachingPoints(int sx, int sy, int tx, int ty) {
        if (sx > tx || sy > ty) return false;
        if (sx == tx && sy == ty) return true;
        return reachingPoints(sx + sy, sy, tx, ty) || reachingPoints(sx, sx + sy, tx, ty);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(sx, sy, tx, ty) {
  let n = 0; A.step(`Try both moves from (${sx}, ${sy}) until (${tx}, ${ty}) is found or passed.`, A.vars({ tx, ty })); const path = [];
  const f = (x, y) => { n++; path.push(`(${x},${y})`); const out = x > tx || y > ty, hit = x === tx && y === ty; A.step(hit ? `(${x}, ${y}) is the target.` : out ? `(${x}, ${y}) is too far: go back.` : `(${x}, ${y}): try both moves.`, A.arr('path', path, { noIdx: true, hl: { [path.length - 1]: hit ? 'ok' : out ? 'bad' : 'cur' } }), A.vars({ 'points tried': n })); const r = hit || (!out && (f(x + y, y) || f(x, x + y))); path.pop(); return r; };
  const r = f(sx, sy); A.step(r ? 'Reachable.' : 'Not reachable.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
""",
        ),
        dict(
            name='Subtract one step at a time',
            idea='Go back with single subtractions.',
            approach=r"""
**Undo one addition.** From `(tx, ty)`, subtract the smaller from the larger until the start is reached or passed.

* Time: **O(max(tx, ty))** — for example when one coordinate is 1.
* Space: **O(1)**
""",
            code=r"""
class ReachingPoints {
public:
    bool reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx >= sx && ty >= sy) {
            if (tx == sx && ty == sy) return true;
            if (tx > ty) tx -= ty;
            else ty -= tx;
        }
        return false;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(sx, sy, x, y) {
  A.step(`Go back from (${x}, ${y}).`, A.vars({ x, y })); const p = [`(${x},${y})`];
  while (x >= sx && y >= sy) { if (x === sx && y === sy) { A.step('This is the start point.', A.arr('points', p, { hl: { [p.length - 1]: 'ok' } }), A.text('Result', 'true', 'ok')); return; } if (x > y) x -= y; else y -= x; p.push(`(${x},${y})`); A.step(`Subtract the smaller coordinate: (${x}, ${y}).`, A.arr('points', p, { hl: { [p.length - 1]: 'cur' } }), A.vars({ x, y })); }
  A.step('Below the start: it cannot be reached.', A.text('Result', 'false', 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
A.scenario('Many equal steps', '(1,2) to (13,2)', () => run(1, 2, 13, 2));
""",
        ),
        dict(
            name='Go backwards with modulo',
            idea='Backwards there is only one possible step: subtract the smaller coordinate from the larger, many times at once.',
            approach=r"""
**Reverse with remainders.** The larger coordinate of a reachable point was just made by an addition, so the previous point is unique. Subtracting repeatedly is a modulo, as in Euclid's algorithm. Stop when a coordinate drops to its start value; then the
other must exceed its start by a multiple of the fixed coordinate.

* Time: **O(log max(tx, ty))** — like Euclid's algorithm.
* Space: **O(1)**
""",
            code=r"""
class ReachingPoints {
public:
    bool reachingPoints(int sx, int sy, int tx, int ty) {
        while (tx > sx && ty > sy) {
            if (tx > ty) tx %= ty;
            else ty %= tx;
        }
        if (tx == sx) return ty >= sy && (ty - sy) % sx == 0;
        if (ty == sy) return tx >= sx && (tx - sx) % sy == 0;
        return false;
    }
};
""",
            trace=r"""
function run(sx, sy, x, y) {
  A.step(`Start from the target (${x}, ${y}) and go back towards (${sx}, ${sy}).`, A.vars({ x, y, sx, sy }));
  while (x > sx && y > sy) { if (x > y) { const o = x; x %= y; A.step(`x is larger: ${o} mod ${y} = ${x}. This undoes ${(o - x) / y} addition${(o - x) / y > 1 ? 's' : ''} of y.`, A.vars({ x, y, sx, sy })); } else { const o = y; y %= x; A.step(`y is ${o === x ? 'not smaller' : 'larger'}: ${o} mod ${x} = ${y}. This undoes ${(o - y) / x} addition${(o - y) / x > 1 ? 's' : ''} of x.`, A.vars({ x, y, sx, sy })); } }
  let r = false; if (x === sx) { r = y >= sy && (y - sy) % sx === 0; A.step(`x has its start value. ${y < sy ? `y = ${y} is already below ${sy}.` : `Is ${y} − ${sy} = ${y - sy} a multiple of ${sx}? ${r ? 'Yes' : 'No'}.`}`, A.vars({ x, y, sx, sy })); } else if (y === sy) { r = x >= sx && (x - sx) % sy === 0; A.step(`y has its start value. ${x < sx ? `x = ${x} is already below ${sx}.` : `Is ${x} − ${sx} = ${x - sx} a multiple of ${sy}? ${r ? 'Yes' : 'No'}.`}`, A.vars({ x, y, sx, sy })); } else A.step('A coordinate fell below its start value.', A.vars({ x, y, sx, sy }));
  A.step(r ? 'The target can be reached.' : 'The target cannot be reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Reachable', '(1,1) to (3,5)', () => run(1, 1, 3, 5));
A.scenario('Large jumps back', '(3,7) to (1003,437)', () => run(3, 7, 3 + 20 * 50, 437));
A.scenario('Equal coordinates', '(1,1) to (2,2)', () => run(1, 1, 2, 2));
""",
        ),
    ],
)
