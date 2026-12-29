"""2145. Count the Hidden Sequences"""

PROBLEM = dict(
    num=2145,
    slug='count-the-hidden-sequences',
    title='Count the Hidden Sequences',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`differences[i]` is the difference between neighbouring elements `i + 1` and `i` of a hidden sequence. All its elements lie in `[lower, upper]`. Return how many sequences are possible.

**Example**
```
[1,-3,4], lower = 1, upper = 6       → 2
[3,-4,5,1,-2], lower = -4, upper = 5 → 4
[4,-7,2], lower = 3, upper = 6       → 0
```

**Constraints**
* `1 <= differences.length <= 10^5`, values up to `10^5` in absolute value
""",
    test=r"""
static HiddenSequences solution;

TEST(examples) {
    expectEqual(2, solution.numberOfArrays({1, -3, 4}, 1, 6));
    expectEqual(4, solution.numberOfArrays({3, -4, 5, 1, -2}, -4, 5));
    expectEqual(0, solution.numberOfArrays({4, -7, 2}, 3, 6));
}
""",
    versions=[
        dict(
            name='Try every first value',
            idea='Build the sequence for each start and check the borders.',
            approach=r"""
**Brute force.** The start determines everything. Stop as soon as a value leaves the range.

* Time: **O(n · (upper - lower))** — a pass for every start.
* Space: **O(1)**
""",
            code=r"""
class HiddenSequences {
public:
    int numberOfArrays(const std::vector<int>& differences, int lower, int upper) {
        int count = 0;
        for (int start = lower; start <= upper; ++start) {
            long long value = start;
            bool inside = true;
            for (int i = 0; i < std::ssize(differences) && inside; ++i) {
                value += differences[i];
                inside = value >= lower && value <= upper;
            }
            if (inside) ++count;
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(D, l, u) {
  let c = 0; A.step(`Try each start from ${l} to ${u}.`, A.arr('differences', D)); for (let s = l; s <= u; s++) { const P = [s]; let o = true; for (const d of D) { P.push(P.at(-1) + d); if (P.at(-1) < l || P.at(-1) > u) { o = false; break; } } if (o) c++; A.step(`Start ${s}: ${o ? 'everything is inside' : `${P.at(-1)} is outside`}.`, A.arr('sequence', P, { hl: { [P.length - 1]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} sequence${c === 1 ? '' : 's'}.`, A.text('Result', c, c ? 'ok' : 'bad'));
}
A.scenario('Two sequences', 'from 1 to 6', () => run([1, -3, 4], 1, 6));
""",
        ),
        dict(
            name='Width of the sequence',
            idea='All sequences have the same shape; only its height range matters.',
            approach=r"""
**Shift the shape.** Start with 0 and compute the lowest and highest point. The shape needs `highest - lowest`; in the allowed range of width `upper - lower`, it can be shifted to `(upper - lower) - (highest - lowest) + 1` places. The sums may exceed an `int`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class HiddenSequences {
public:
    int numberOfArrays(const std::vector<int>& differences, int lower, int upper) {
        long long value = 0, min = 0, max = 0;
        for (int d : differences) {
            value += d;
            min = std::min(min, value);
            max = std::max(max, value);
        }
        return static_cast<int>(std::max<long long>(0, (upper - lower) - (max - min) + 1));
    }
};
""",
            trace=r"""
function run(D, l, u) {
  const P = [0]; A.step('Start the shape at 0.', A.arr('differences', D), A.arr('shape', P)); D.forEach((d, i) => { P.push(P.at(-1) + d); const m = Math.min(...P), M = Math.max(...P); A.step(`${d < 0 ? '−' : '+'} ${Math.abs(d)}: ${P.at(-1)}.`, A.arr('differences', D, { hl: { [i]: 'cur' } }), A.arr('shape', P, { hl: { [P.indexOf(m)]: 'alt', [P.indexOf(M)]: 'ok' } }), A.vars({ lowest: m, highest: M })); }); const w = Math.max(...P) - Math.min(...P), r = Math.max(0, u - l - w + 1); A.step(`The shape is ${w} high, the range ${u - l}: ${r ? `${u - l} − ${w} + 1 = ${r} places` : 'it does not fit'}.`, A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Four places', 'from −4 to 5', () => run([3, -4, 5, 1, -2], -4, 5));
A.scenario('Does not fit', 'from 3 to 6', () => run([4, -7, 2], 3, 6));
""",
        ),
    ],
)
