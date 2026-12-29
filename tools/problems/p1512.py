"""1512. Number of Good Pairs"""

PROBLEM = dict(
    num=1512,
    slug='number-of-good-pairs',
    title='Number of Good Pairs',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
A pair `(i, j)` is good if `nums[i] == nums[j]` and `i < j`. Return the number of good pairs.

**Example**
```
[1,2,3,1,1,3] → 4,   [1,1,1,1] → 6,   [1,2,3] → 0
```

**Constraints**
* `1 <= nums.length <= 100`; `1 <= nums[i] <= 100`
""",
    test=r"""
static NumberOfGoodPairs solution;

TEST(examples) {
    expectEqual(4, solution.numIdenticalPairs({1, 2, 3, 1, 1, 3}));
    expectEqual(6, solution.numIdenticalPairs({1, 1, 1, 1}));
    expectEqual(0, solution.numIdenticalPairs({1, 2, 3}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Count the equal numbers behind each number.',
            approach=r"""
**Brute force.** Beginning at `i + 1` counts each pair once.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class NumberOfGoodPairs {
public:
    int numIdenticalPairs(const std::vector<int>& nums) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[i] == nums[j]) ++pairs;
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let p = 0; A.step('Search equal numbers behind each number.', A.arr('nums', a)); a.forEach((x, i) => { const J = a.map((_, j) => j).filter(j => j > i && a[j] === x); p += J.length; A.step(`${x} at ${i}: ${J.length || 'no'} pair${J.length === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...Object.fromEntries(J.map(j => [j, 'ok'])) } }), A.vars({ pairs: p })); }); A.step(`${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Four pairs', '[1,2,3,1,1,3]', () => run([1, 2, 3, 1, 1, 3]));
A.scenario('All equal', '[1,1,1,1]', () => run([1, 1, 1, 1]));
""",
        ),
        dict(
            name='Running counts',
            idea='Each new copy of a value pairs with every earlier copy of it.',
            approach=r"""
**Count as you go.** When a value appears for the k-th time, it forms `k - 1` new pairs; add the current count before incrementing it.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class NumberOfGoodPairs {
public:
    int numIdenticalPairs(const std::vector<int>& nums) {
        std::vector<int> seen(101);
        int pairs = 0;
        for (int x : nums) pairs += seen[x]++;
        return pairs;
    }
};
""",
            trace=r"""
function run(a) {
  const seen = {}; let pairs = 0;
  a.forEach((x, i) => { const before = seen[x] || 0; pairs += before; seen[x] = before + 1; A.step(`${x} has appeared ${before} time${before === 1 ? '' : 's'} before: ${before} new pair${before === 1 ? '' : 's'}. Total ${pairs}.`, A.arr('nums', a, { hl: { [i]: before ? 'ok' : 'cur', ...Object.fromEntries(a.slice(0, i).map((v, t) => [t, v === x ? 'sel' : ''])) } }), A.map('seen so far', seen)); });
  A.step(`${pairs} good pairs.`, A.text('Result', pairs, 'ok'));
}
A.scenario('Classic', 'nums = [1,2,3,1,1,3]', () => run([1, 2, 3, 1, 1, 3]));
""",
        ),
    ],
)
