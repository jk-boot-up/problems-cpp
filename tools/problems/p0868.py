"""868. Binary Gap"""

PROBLEM = dict(
    num=868,
    slug='binary-gap',
    title='Binary Gap',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return the longest distance between two adjacent 1s in the binary form of `n`, or 0 if there are fewer than two. Only 0s may lie between adjacent 1s.

**Example**
```
22 (10110) → 2
8 (1000)   → 0
5 (101)    → 2
```

**Constraints**
* `1 <= n <= 10^9`
""",
    test=r"""
static BinaryGap solution;

TEST(examples) {
    expectEqual(2, solution.binaryGap(22));
    expectEqual(0, solution.binaryGap(8));
    expectEqual(2, solution.binaryGap(5));
    expectEqual(1, solution.binaryGap(6));
}
""",
    versions=[
        dict(
            name='Check every bit',
            idea='Shift through all bits and remember the position of the last 1.',
            approach=r"""
**Bit by bit.** For each position, if the bit is set, compare with the last set position.

* Time: **O(log n)** — every bit once, also the zeros.
* Space: **O(1)**
""",
            code=r"""
class BinaryGap {
public:
    int binaryGap(int n) {
        int best = 0, last = -1;
        for (int at = 0; at < 31; ++at) {
            if (((n >> at) & 1) == 0) continue;
            if (last >= 0) best = std::max(best, at - last);
            last = at;
        }
        return best;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  const b = n.toString(2), L = b.length; let last = -1, best = 0; A.step('Look at every bit, from the right.', A.chars('binary', b)); for (let p = 0; p < L; p++) { const one = b[L - 1 - p] === '1'; let s = `Bit ${p} is 0.`; if (one) { s = last < 0 ? `Bit ${p} is the first 1.` : `Bit ${p} is 1: distance ${p - last}.`; if (last >= 0) best = Math.max(best, p - last); last = p; } A.step(s, A.chars('binary', b, { hl: { [L - 1 - p]: one ? 'ok' : 'cur' } }), A.vars({ 'last 1 at': last < 0 ? '–' : last, best })); } A.step(`Longest distance: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Several ones', 'n = 22', () => run(22));
""",
        ),
        dict(
            name='Jump from one bit to the next',
            idea='Remove the lowest set bit again and again and compare neighbouring positions.',
            approach=r"""
**Trailing zeros.** `n & (n - 1)` clears the lowest 1. After that, the number of trailing zeros is the position of the next one. The difference of two positions is their distance.

* Time: **O(log n)** — one step per set bit.
* Space: **O(1)**
""",
            code=r"""
class BinaryGap {
public:
    int binaryGap(int n) {
        int best = 0, last = std::countr_zero(static_cast<unsigned>(n));
        for (n &= n - 1; n != 0; n &= n - 1) {
            int at = std::countr_zero(static_cast<unsigned>(n));
            best = std::max(best, at - last);
            last = at;
        }
        return best;
    }
};
""",
            trace=r"""
function run(n) {
  const b = n.toString(2), L = b.length; let last = -1, best = 0; A.step(`${n} in binary. Go from the lowest 1 upwards.`, A.chars('binary', b)); for (let p = 0; p < L; p++) { if (b[L - 1 - p] === '0') continue; const d = last < 0 ? 0 : p - last; best = Math.max(best, d); A.step(last < 0 ? `The lowest 1 is at bit ${p}.` : `The next 1 is at bit ${p}: distance ${d}.`, A.chars('binary', b, { hl: { [L - 1 - p]: 'cur', ...(last >= 0 ? { [L - 1 - last]: 'ok' } : {}) } }), A.vars({ best })); last = p; } A.step('No 1 is left.', A.chars('binary', b), A.vars({ best })); A.step(`Longest distance: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Several ones', 'n = 22', () => run(22));
A.scenario('A wide gap', 'n = 145', () => run(145));
""",
        ),
    ],
)
