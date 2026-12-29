"""1863. Sum of All Subset XOR Totals"""

PROBLEM = dict(
    num=1863,
    slug='sum-of-all-subset-xor-totals',
    title='Sum of All Subset XOR Totals',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return the sum of the XOR of all subsets of `nums`. The empty subset gives 0; equal subsets from different places count separately.

**Example**
```
[1,3]         → 6    (0 + 1 + 3 + 2)
[5,1,6]       → 28
[3,4,5,6,7,8] → 480
```

**Constraints**
* `1 <= nums.length <= 12`
""",
    test=r"""
static SubsetXorTotals solution;

TEST(examples) {
    expectEqual(6, solution.subsetXORSum({1, 3}));
    expectEqual(28, solution.subsetXORSum({5, 1, 6}));
    expectEqual(480, solution.subsetXORSum({3, 4, 5, 6, 7, 8}));
    expectEqual(7, solution.subsetXORSum({7}));
}
""",
    versions=[
        dict(
            name='Take or leave',
            idea='Build all subsets recursively and pass their XOR along.',
            approach=r"""
**Recursion.** At each number, the subset splits into one with and one without it. At the end, the XOR of the subset is the result of this branch.

* Time: **O(2^n)** — one leaf per subset.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class SubsetXorTotals {
public:
    int subsetXORSum(const std::vector<int>& nums) { return sum(nums, 0, 0); }

private:
    int sum(const std::vector<int>& nums, int i, int xor_) {
        if (i == std::ssize(nums)) return xor_;
        return sum(nums, i + 1, xor_) + sum(nums, i + 1, xor_ ^ nums[i]);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  let t = 0; const C = []; A.step('Leave or take every number.', A.arr('nums', a)); const f = (i, x) => { if (i === a.length) { t += x; const S = a.filter((_, j) => C[j]); A.step(S.length ? `Subset ${S.join(', ')}: XOR ${x}.` : 'Empty subset: 0.', A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, C[j] ? 'ok' : ''])) }), A.vars({ xor: x, total: t })); return; } C[i] = false; f(i + 1, x); C[i] = true; f(i + 1, x ^ a[i]); C[i] = false; }; f(0, 0); A.step(`Total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three numbers', '[5,1,6]', () => run([5, 1, 6]));
""",
        ),
        dict(
            name='Each bit counts in half of the subsets',
            idea='If any number has a bit, exactly half of all subsets have it in their XOR.',
            approach=r"""
**Pair up the subsets.** Take one number with the bit. Every subset without it has a partner with it, and exactly one of the two has the bit in its XOR. So each bit that occurs contributes its value `2^(n-1)` times. The occurring bits together are the OR of all numbers.

* Time: **O(n)** — one pass for the OR.
* Space: **O(1)**
""",
            code=r"""
class SubsetXorTotals {
public:
    int subsetXORSum(const std::vector<int>& nums) {
        int bits = 0;
        for (int x : nums) bits |= x;
        return bits << (static_cast<int>(nums.size()) - 1);
    }
};
""",
            trace=r"""
function run(a) {
  const W = 4, B = x => [...x.toString(2).padStart(W, '0')]; let o = 0; A.step('Which bits occur at all?', A.arr('nums', a), A.grid('in binary', a.map(B))); a.forEach((x, i) => { o |= x; A.step(`OR with ${x}: ${o}.`, A.grid('in binary', a.map(B), { hl: Object.fromEntries(B(x).flatMap((c, j) => (c === '1' ? [[`${i},${j}`, 'ok']] : []))) }), A.chars('bits so far', B(o)), A.vars({ or: o })); }); const n = a.length, r = o << (n - 1); A.step(`There are ${1 << n} subsets. Each bit is set in the XOR of ${1 << (n - 1)}.`, A.vars({ or: o, 'half of the subsets': 1 << (n - 1) })); A.step(`${o} · ${1 << (n - 1)} = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Three numbers', '[5,1,6]', () => run([5, 1, 6]));
A.scenario('Six numbers', '[3,4,5,6,7,8]', () => run([3, 4, 5, 6, 7, 8]));
""",
        ),
    ],
)
