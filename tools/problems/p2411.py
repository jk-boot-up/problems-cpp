"""2411. Smallest Subarrays With Maximum Bitwise OR"""

PROBLEM = dict(
    num=2411,
    slug='smallest-subarrays-with-maximum-bitwise-or',
    title='Smallest Subarrays With Maximum Bitwise OR',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
For each start `i`, return the length of the shortest subarray beginning at `i` that has the largest possible OR of all subarrays from `i`.

**Example**
```
[1,0,2,1,3] → [3,3,2,2,1]
[1,2]       → [2,1]
```

**Constraints**
* up to `10^5` numbers up to `10^9`
""",
    test=r"""
static SmallestOrSubarrays solution;

TEST(examples) {
    expectEqual({3, 3, 2, 2, 1}, solution.smallestSubarrays({1, 0, 2, 1, 3}));
    expectEqual({2, 1}, solution.smallestSubarrays({1, 2}));
    expectEqual({1, 1}, solution.smallestSubarrays({0, 0}));
}
""",
    versions=[
        dict(
            name='Extend until nothing is missing',
            idea='Compute the largest OR of each suffix and extend from every start until it is reached.',
            approach=r"""
**Brute force.** The largest OR from `i` on is the OR of the whole suffix.

* Time: **O(n²)** — if the last number has a bit that no other one has.
* Space: **O(n)** — the ORs of the suffixes.
""",
            code=r"""
class SmallestOrSubarrays {
public:
    std::vector<int> smallestSubarrays(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> suffix(n + 1);
        std::vector<int> out(n);
        for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] | nums[i];
        for (int i = 0; i < n; ++i) {
            int or_ = nums[i], end = i;
            while (or_ != suffix[i]) or_ |= nums[++end];
            out[i] = end - i + 1;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, S = a.map((_, i) => a.slice(i).reduce((x, y) => x | y)), R = a.map(() => ''); A.step('Largest OR from each index on.', A.arr('nums', a), A.arr('suffix OR', S)); for (let i = 0; i < n; i++) { let o = a[i], e = i; while (o !== S[i]) o |= a[++e]; R[i] = e - i + 1; A.step(`From ${i}: ${a.slice(i, e + 1).join(' | ')} = ${o}. Length ${R[i]}.`, A.arr('nums', a, { range: [i, e], hl: { [i]: 'cur' } }), A.arr('suffix OR', S, { hl: { [i]: 'ok' } }), A.arr('lengths', R, { hl: { [i]: 'ok' } })); } A.step('All lengths.', A.arr('Result', R));
}
A.scenario('Bits far apart', '[1,0,2,1,3]', () => run([1, 0, 2, 1, 3]));
""",
        ),
        dict(
            name='Next place of every bit',
            idea='Go from right to left and remember where each bit occurs next.',
            approach=r"""
**One position per bit.** The largest OR contains every bit that still occurs from `i` on. For each bit, `next[b]` is the first index from `i` on with this bit. The subarray must reach the farthest of these positions; if there are none, length 1 is enough.

* Time: **O(30 · n)** — 30 bits per index.
* Space: **O(1)** — 30 positions.
""",
            code=r"""
class SmallestOrSubarrays {
public:
    std::vector<int> smallestSubarrays(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> next(30);
        std::vector<int> out(n);
        for (int i = n - 1; i >= 0; --i) {
            int end = i;
            for (int b = 0; b < 30; ++b) {
                if (((nums[i] >> b) & 1) == 1) next[b] = i;
                end = std::max(end, next[b]);
            }
            out[i] = end - i + 1;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, W = Math.max(1, Math.max(...a).toString(2).length), X = new Array(W).fill('–'), R = a.map(() => ''); A.step('Go from right to left.', A.arr('nums', a), A.arr('in binary', a.map(x => x.toString(2).padStart(W, '0')))); for (let i = n - 1; i >= 0; i--) { const h = {}; for (let b = 0; b < W; b++) if ((a[i] >> b) & 1) { X[b] = i; h[b] = 'ok'; } const e = Math.max(i, ...X.filter(x => x !== '–')); R[i] = e - i + 1; A.step(`Index ${i}, value ${a[i]}: the farthest needed position is ${e}, length ${R[i]}.`, A.arr('nums', a, { range: [i, e], hl: { [i]: 'cur' } }), A.arr('next index of bit', X, { hl: h }), A.arr('lengths', R, { hl: { [i]: 'ok' } })); } A.step('All lengths.', A.arr('Result', R));
}
A.scenario('Bits far apart', '[1,0,2,1,3]', () => run([1, 0, 2, 1, 3]));
A.scenario('One number has all bits', '[4,1,7,2,0]', () => run([4, 1, 7, 2, 0]));
""",
        ),
    ],
)
