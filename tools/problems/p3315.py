"""3315. Construct the Minimum Bitwise Array II"""

PROBLEM = dict(
    num=3315,
    slug='construct-the-minimum-bitwise-array-ii',
    title='Construct the Minimum Bitwise Array II',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
For each prime number `x` in `nums`, find the smallest `a` with `a OR (a + 1) = x`, or `-1` if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `10^9`
""",
    test=r"""
static MinimumBitwiseArray solution;

TEST(examples) {
    expectEqual({-1, 1, 4, 3}, solution.minBitwiseArray({2, 3, 5, 7}));
    expectEqual({9, 12, 15}, solution.minBitwiseArray({11, 13, 31}));
    expectEqual({999999936}, solution.minBitwiseArray({999999937}));
}
""",
    versions=[
        dict(
            name='Try to remove each bit',
            idea='Turn off one bit after the other and test the condition.',
            approach=r"""
**Search with a test.** `a` differs from `x` in only one bit, so 30 candidates are enough. Begin with the highest bit: the first success is the smallest answer.

* Time: **O(30 · n)** — up to 30 tests per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(ans); ++i) {
            int x = nums[i];
            ans[i] = -1;
            for (int bit = 1 << 29; bit > 0 && ans[i] < 0; bit >>= 1) {
                int a = x - bit;
                if ((x & bit) != 0 && (a | (a + 1)) == x) ans[i] = a;
            }
        }
        return ans;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(N) {
  const R = N.map(() => ''); A.step('Turn off single bits, the highest first.', A.arr('nums', N)); N.forEach((x, i) => { const b = x.toString(2), W = b.length; R[i] = -1; for (let k = W - 1; k >= 0 && R[i] < 0; k--) { if (!((x >> k) & 1)) continue; const a = x - (1 << k), o = (a | (a + 1)) === x; if (o) R[i] = a; A.step(`${x} without ${1 << k}: ${a} OR ${a + 1} = ${a | (a + 1)}${o ? ', correct' : `, not ${x}`}.`, A.chars('a', a.toString(2).padStart(W, '0'), { hl: { [W - 1 - k]: o ? 'ok' : 'bad' } }), A.arr('ans', R, { hl: { [i]: o ? 'ok' : 'cur' } })); } }); A.step('All numbers are done.', A.arr('Result', R));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer endings', '[11,23,31]', () => run([11, 23, 31]));
""",
        ),
        dict(
            name='Remove one of the last ones',
            idea='OR with the successor fills the lowest zero, so the answer lacks exactly one of the trailing ones.',
            approach=r"""
**What the OR does.** Adding 1 turns the lowest zero of `a` into a one; `a OR (a + 1)` is `a` with this zero filled. Read backwards: turn one of the trailing ones of `x` into a zero. The highest one of them saves the most. `x + 1` has its lowest set bit directly above the trailing ones, and half of this bit is the one we need. The even prime 2 has no trailing one.

* Time: **O(n)** — constant work per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(ans); ++i) {
            int x = nums[i], above = (x + 1) & -(x + 1);
            ans[i] = x == 2 ? -1 : x - above / 2;
        }
        return ans;
    }
};
""",
            trace=r"""
function run(N) {
  const R = N.map(() => ''); A.step('Look at the ones at the end of each number.', A.arr('nums', N), A.arr('in binary', N.map(x => x.toString(2)))); N.forEach((x, i) => { const b = x.toString(2), W = b.length; if (x === 2) { R[i] = -1; A.step('2 is even: there is no one at the end.', A.chars('x', b, { hl: { [W - 1]: 'bad' } }), A.arr('ans', R, { hl: { [i]: 'bad' } })); return; } const l = (x + 1) & -(x + 1), t = Math.log2(l), a = x - l / 2; R[i] = a; A.step(`${x} ends with ${t} one${t > 1 ? 's' : ''}; the highest of them is worth ${l / 2}.`, A.chars('x', b, { hl: Object.fromEntries([...Array(t).keys()].map(k => [W - 1 - k, k === t - 1 ? 'cur' : 'sel'])) }), A.vars({ x, 'lowest bit of x + 1': l })); A.step(`${x} − ${l / 2} = ${a}. Check: ${a} OR ${a + 1} = ${a | (a + 1)}.`, A.chars('a', a.toString(2).padStart(W, '0'), { hl: { [W - t]: 'ok' } }), A.chars('a + 1', (a + 1).toString(2).padStart(W, '0')), A.arr('ans', R, { hl: { [i]: 'ok' } })); }); A.step('All numbers are done.', A.arr('Result', R));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer endings', '[11,23,31]', () => run([11, 23, 31]));
""",
        ),
    ],
)
