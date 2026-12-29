"""525. Contiguous Array"""

PROBLEM = dict(
    num=525,
    slug='contiguous-array',
    title='Contiguous Array',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Given a binary array, return the length of the longest contiguous subarray with an equal number of 0s and 1s.

**Example**
```
[0,1]                 → 2
[0,1,0]               → 2
[0,1,1,1,1,1,0,0,0]   → 6
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static ContiguousArray solution;

TEST(examples) {
    expectEqual(2, solution.findMaxLength({0, 1}));
    expectEqual(2, solution.findMaxLength({0, 1, 0}));
    expectEqual(6, solution.findMaxLength({0, 1, 1, 1, 1, 1, 0, 0, 0}));
    expectEqual(6, solution.findMaxLength({0, 0, 1, 0, 0, 0, 1, 1}));
    expectEqual(0, solution.findMaxLength({1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Test all parts',
            idea='Keep the balance of ones and zeros for each start.',
            approach=r"""
**Brute force.** A one counts +1 and a zero counts -1. Whenever the balance is 0, the part contains equally many of both.

* Time: **O(n²)** — all pairs of start and end.
* Space: **O(1)**
""",
            code=r"""
class ContiguousArray {
public:
    int findMaxLength(const std::vector<int>& nums) {
        int best = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int balance = 0;
            for (int end = start; end < std::ssize(nums); ++end) {
                balance += nums[end] == 1 ? 1 : -1;
                if (balance == 0) best = std::max(best, end - start + 1);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('A one counts +1, a zero -1.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0, e = -1; const B = a.map(() => ''); for (let j = i; j < a.length; j++) { s += a[j] ? 1 : -1; B[j] = s; if (!s) e = j; } const l = e < 0 ? 0 : e - i + 1, n = l > b; b = Math.max(b, l); A.step(e < 0 ? `From ${i}: the balance never becomes 0.` : `From ${i}: balance 0 for the last time at ${e}, length ${l}${n ? ', a new maximum' : ''}.`, A.arr('nums', a, { range: [i, e < 0 ? a.length - 1 : e], hl: { [i]: 'cur' } }), A.arr('balance', B, { hl: { [e]: 'ok' } }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Not the whole array', '[0,1,1,1,0,0,1]', () => run([0, 1, 1, 1, 0, 0, 1]));
A.scenario('Only ones', '[1,1,1]', () => run([1, 1, 1]));
""",
        ),
        dict(
            name='Earliest index of each balance',
            idea='Count 0 as −1; equal running balances mark a stretch with as many 0s as 1s.',
            approach=r"""
**Balance.** Add +1 for a 1 and -1 for a 0. A subarray is balanced exactly when the running balance is the same at both ends. The balance
stays within `[-n, n]`, so a plain array (offset by `n`) stores the earliest index of each balance; no hash map is needed.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the `2n + 1` slots.
""",
            code=r"""
class ContiguousArray {
public:
    int findMaxLength(const std::vector<int>& nums) {
        int n = std::ssize(nums), balance = n, best = 0;
        std::vector<int> first(2 * n + 1, -2);
        first[n] = -1;
        for (int i = 0; i < n; ++i) {
            balance += nums[i] == 1 ? 1 : -1;
            if (first[balance] == -2) first[balance] = i;
            else best = std::max(best, i - first[balance]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(nums) {
  const first = new Map([[0, -1]]); let bal = 0, best = 0, range = null;
  A.step('Treat 0 as −1 and 1 as +1. Balance 0 is seen before the array (index −1).', A.arr('nums', nums), A.vars({ balance: 0, best }));
  for (let i = 0; i < nums.length; i++) {
    bal += nums[i] ? 1 : -1;
    if (!first.has(bal)) { first.set(bal, i); A.step(`Balance ${bal} first appears at index ${i}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.vars({ balance: bal, best }), A.map('balance → first index', first)); }
    else { const len = i - first.get(bal); if (len > best) { best = len; range = [first.get(bal) + 1, i]; } A.step(`Balance ${bal} was seen at index ${first.get(bal)}: nums[${first.get(bal) + 1}..${i}] is balanced, length ${len}.`, A.arr('nums', nums, { range: [first.get(bal) + 1, i] }), A.vars({ balance: bal, best })); }
  }
  A.step(`Longest balanced stretch: ${best}.`, A.arr('nums', nums, range ? { range } : {}), A.text('Result', best, 'ok'));
}
A.scenario('Long run', '[0,1,1,1,1,1,0,0,0]', () => run([0, 1, 1, 1, 1, 1, 0, 0, 0]));
""",
        ),
    ],
)
