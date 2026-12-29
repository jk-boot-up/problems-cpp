"""2833. Furthest Point From Origin"""

PROBLEM = dict(
    num=2833,
    slug='furthest-point-from-origin',
    title='Furthest Point From Origin',
    diff='Easy',
    topic='Counting',
    spec=r"""
Each move goes one step left (`L`) or right (`R`) on the number line, starting at 0. For a blank `_`, you choose the direction. Return the largest possible distance from 0 after all moves.

**Example**
```
"L_RL__R" → 3
"_R__LL_" → 5
"_______" → 7
```

**Constraints**
* up to `50` moves
""",
    test=r"""
static FurthestPoint solution;

TEST(examples) {
    expectEqual(3, solution.furthestDistanceFromOrigin("L_RL__R"));
    expectEqual(5, solution.furthestDistanceFromOrigin("_R__LL_"));
    expectEqual(7, solution.furthestDistanceFromOrigin("_______"));
}
""",
    versions=[
        dict(
            name='Walk twice',
            idea='Try all blanks to the right, then all blanks to the left.',
            approach=r"""
**Two candidates.** The furthest point is the furthest one on the right or on the left. Mixing directions never helps.

* Time: **O(n)** — two passes.
* Space: **O(1)**
""",
            code=r"""
class FurthestPoint {
public:
    int furthestDistanceFromOrigin(const std::string& moves) { return std::max(walk(moves, 1), walk(moves, -1)); }

private:
    int walk(const std::string& moves, int blank) {
        int position = 0;
        for (char c : moves) position += c == 'R' ? 1 : c == 'L' ? -1 : blank;
        return std::abs(position);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  A.step('Walk once with each direction for the blanks.', A.chars('moves', s)); const D = [1, -1].map(d => { let p = 0; [...s].forEach((c, i) => { p += c === 'R' ? 1 : c === 'L' ? -1 : d; A.step(`Blanks to the ${d > 0 ? 'right' : 'left'}, move ${i}: position ${p}.`, A.chars('moves', [...s].map(x => (x === '_' ? (d > 0 ? 'R' : 'L') : x)), { hl: { [i]: c === '_' ? 'alt' : 'cur' } }), A.vars({ position: p })); }); return Math.abs(p); }); A.step(`Larger distance of ${D[0]} and ${D[1]}.`, A.text('Result', Math.max(...D), 'ok'));
}
A.scenario('Left is ahead', '"_R__LL_"', () => run('_R__LL_'));
""",
        ),
        dict(
            name='Blanks strengthen the larger side',
            idea='All blanks should go in the direction that is already ahead.',
            approach=r"""
**Count.** The fixed moves end at a distance of `|R - L|`. Each blank adds one more step in the same direction.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class FurthestPoint {
public:
    int furthestDistanceFromOrigin(const std::string& moves) {
        int position = 0, blanks = 0;
        for (char c : moves) {
            if (c == 'R') ++position;
            else if (c == 'L') --position;
            else ++blanks;
        }
        return std::abs(position) + blanks;
    }
};
""",
            trace=r"""
function run(s) {
  let p = 0, b = 0; A.step('Count the fixed moves and the blanks.', A.chars('moves', s), A.vars({ position: 0, blanks: 0 })); [...s].forEach((c, i) => { if (c === 'R') p++; else if (c === 'L') p--; else b++; A.step(c === '_' ? 'A blank: decide later.' : `${c}: one step to the ${c === 'R' ? 'right' : 'left'}.`, A.chars('moves', s, { hl: { [i]: c === '_' ? 'alt' : 'cur' } }), A.vars({ position: p, blanks: b })); }); A.step(p ? `The fixed moves lead to the ${p > 0 ? 'right' : 'left'}: all blanks go there too.` : 'The fixed moves cancel out: any direction is fine for the blanks.', A.vars({ position: p, blanks: b })); A.step(`${Math.abs(p)} + ${b} = ${Math.abs(p) + b}.`, A.text('Result', Math.abs(p) + b, 'ok'));
}
A.scenario('Left is ahead', '"_R__LL_"', () => run('_R__LL_'));
A.scenario('Balanced', '"L_RR_L"', () => run('L_RR_L'));
""",
        ),
    ],
)
