"""1827. Minimum Operations to Make the Array Increasing"""

PROBLEM = dict(
    num=1827,
    slug='minimum-operations-to-make-the-array-increasing',
    title='Minimum Operations to Make the Array Increasing',
    diff='Easy',
    topic='Greedy',
    spec=r"""
One operation adds 1 to an element. Return the smallest number of operations that make `nums` strictly increasing.

**Example**
```
[1,1,1]     → 3
[1,5,2,4,1] → 14
```

**Constraints**
* `1 <= nums.length <= 5000`
""",
    test=r"""
static MakeArrayIncreasing solution;

TEST(examples) {
    expectEqual(3, solution.minOperations({1, 1, 1}));
    expectEqual(14, solution.minOperations({1, 5, 2, 4, 1}));
    expectEqual(0, solution.minOperations({8}));
}
""",
    versions=[
        dict(
            name='Compute the final value directly',
            idea='The final value at i is the largest nums[j] + (i - j) among all j up to i.',
            approach=r"""
**Prefix maximum.** Every earlier element forces at least its own value plus the distance. So keep the maximum of `nums[j] - j`; the final value is this maximum plus `i`. This removes the dependence on the changed neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MakeArrayIncreasing {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, max = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            max = std::max(max, nums[i] - i);
            operations += max + i - nums[i];
        }
        return operations;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let m = -Infinity, c = 0; const d = a.map((x, i) => x - i); A.step('Subtract the index from every value.', A.arr('nums', a), A.arr('nums[i] − i', d)); a.forEach((x, i) => { m = Math.max(m, d[i]); c += m + i - x; A.step(`Largest difference ${m}: the final value is ${m} + ${i} = ${m + i}, so add ${m + i - x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('nums[i] − i', d, { hl: { [d.indexOf(m)]: 'ok' } }), A.vars({ operations: c })); }); A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Falling parts', '[1,5,2,4,1]', () => run([1, 5, 2, 4, 1]));
""",
        ),
        dict(
            name='Raise only what is necessary',
            idea='Each element needs to be at least one more than the final value before it.',
            approach=r"""
**From left to right.** Keep the final value of the previous element. The current one becomes `max(value, previous + 1)`; more would only make the rest harder.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MakeArrayIncreasing {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, last = 0;
        for (int x : nums) {
            last = std::max(x, last + 1);
            operations += last - x;
        }
        return operations;
    }
};
""",
            trace=r"""
function run(a) {
  let l = 0, c = 0; const o = a.slice(); A.step('Go from left to right.', A.arr('nums', o)); a.forEach((x, i) => { const n = Math.max(x, l + 1); c += n - x; o[i] = n; A.step(n > x ? `${x} must be larger than ${l}: raise it to ${n} with ${n - x} operation${n - x > 1 ? 's' : ''}.` : `${x} is large enough.`, A.arr('nums', o, { hl: { [i]: n > x ? 'cur' : 'ok' } }), A.vars({ operations: c })); l = n; }); A.step(`${c} operations.`, A.text('Result', c, 'ok'));
}
A.scenario('Equal numbers', '[1,1,1]', () => run([1, 1, 1]));
A.scenario('Falling parts', '[1,5,2,4,1]', () => run([1, 5, 2, 4, 1]));
""",
        ),
    ],
)
