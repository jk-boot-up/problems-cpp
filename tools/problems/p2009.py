"""2009. Minimum Number of Operations to Make Array Continuous"""

PROBLEM = dict(
    num=2009,
    slug='minimum-number-of-operations-to-make-array-continuous',
    title='Minimum Number of Operations to Make Array Continuous',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
In one operation, replace any element by any integer. `nums` is continuous if all elements are different and `max - min == n - 1`. Return the fewest operations.

**Example**
```
[4,2,5,3]        → 0
[1,2,3,5,6]      → 1
[1,10,100,1000]  → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MakeArrayContinuous solution;

TEST(examples) {
    expectEqual(0, solution.minOperations({4, 2, 5, 3}));
    expectEqual(1, solution.minOperations({1, 2, 3, 5, 6}));
    expectEqual(3, solution.minOperations({1, 10, 100, 1000}));
    expectEqual(2, solution.minOperations({7, 7, 7}));
    expectEqual(0, solution.minOperations({5}));
}
""",
    versions=[
        dict(
            name='Try every start',
            idea='For each value as the smallest, count the different values in its block.',
            approach=r"""
**Brute force.** Put the values into a set. For each different value `x`, count how many others lie in `[x, x + n - 1]`.

* Time: **O(n²)** — all pairs of values.
* Space: **O(n)** — the set.
""",
            code=r"""
class MakeArrayContinuous {
public:
    int minOperations(const std::vector<int>& nums) {
        MyHashSet<int> values;
        for (int x : nums) values.insert(x);
        int keep = 0;
        for (int x : values) {
            int inside = 0;
            for (int y : values)
                if (y >= x && y - x < std::ssize(nums)) ++inside;
            keep = std::max(keep, inside);
        }
        return std::ssize(nums) - keep;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, u = [...new Set(a)]; let k = 0; A.step(`Different values. Try each as the start of a block of ${n}.`, A.arr('values', u)); u.forEach((x, i) => { const o = u.map(y => y >= x && y < x + n), c = o.filter(Boolean).length; k = Math.max(k, c); A.step(`Block ${x} to ${x + n - 1}: ${c} value${c > 1 ? 's' : ''} inside.`, A.arr('values', u, { hl: { ...Object.fromEntries(o.map((b, j) => [j, b ? 'ok' : ''])), [i]: 'cur' } }), A.vars({ keep: k })); }); A.step(`Replace ${n} − ${k} = ${n - k}.`, A.text('Result', n - k, 'ok'));
}
A.scenario('One gap', '[1,2,3,5,6]', () => run([1, 2, 3, 5, 6]));
""",
        ),
        dict(
            name='Keep as many values as possible',
            idea='Among the sorted different values, find the window of width n that contains the most.',
            approach=r"""
**Fix the smallest kept value.** The result is a block of `n` consecutive integers. If it starts at `x`, all different values in `[x, x + n - 1]` can stay, and every other element must be replaced. Sort, remove duplicates, and slide a window to find the largest number of values that can stay.

* Time: **O(n log n)** — sorting; the window is linear.
* Space: **O(1)** — besides sorting; duplicates are removed in place.
""",
            code=r"""
class MakeArrayContinuous {
public:
    int minOperations(std::vector<int> nums) {
        int n = std::ssize(nums), m = 1, keep = 0;
        std::sort(nums.begin(), nums.end());
        for (int i = 1; i < n; ++i)
            if (nums[i] != nums[i - 1]) nums[m++] = nums[i];
        for (int from = 0, to = 0; to < m; ++to) {
            while (nums[to] - nums[from] >= n) ++from;
            keep = std::max(keep, to - from + 1);
        }
        return n - keep;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, u = [...new Set(a)].sort((x, y) => x - y); let f = 0, k = 0; A.step('Start with the array.', A.arr('nums', a)); A.step('Sort it and remove duplicates.', A.arr('values', u)); u.forEach((x, t) => { while (x - u[f] >= n) f++; k = Math.max(k, t - f + 1); A.step(`Values from ${u[f]} to ${x} fit into a block of ${n}: ${t - f + 1} can stay.`, A.arr('values', u, { range: [f, t], hl: { [t]: 'cur' } }), A.vars({ keep: k })); }); A.step(`Replace ${n} − ${k} = ${n - k}.`, A.text('Result', n - k, 'ok'));
}
A.scenario('One gap', '[1,2,3,5,6]', () => run([1, 2, 3, 5, 6]));
A.scenario('With duplicates', '[8,5,9,9,8,4]', () => run([8, 5, 9, 9, 8, 4]));
""",
        ),
    ],
)
