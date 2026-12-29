"""2615. Sum of Distances"""

PROBLEM = dict(
    num=2615,
    slug='sum-of-distances',
    title='Sum of Distances',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
For each index `i`, return the sum of `|i - j|` over all other indices `j` with `nums[j] == nums[i]`.

**Example**
```
[1,3,1,1,2] → [5,0,3,4,0]
[0,5,3]     → [0,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static SumOfDistances solution;

TEST(examples) {
    expectEqual({5, 0, 3, 4, 0}, solution.distance({1, 3, 1, 1, 2}));
    expectEqual({0, 0, 0}, solution.distance({0, 5, 3}));
    expectEqual({3, 2, 3}, solution.distance({4, 4, 4}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Add the distance for every pair of equal elements.',
            approach=r"""
**Brute force.** Each pair adds its distance to both elements.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the result.
""",
            code=r"""
class SumOfDistances {
public:
    std::vector<long long> distance(const std::vector<int>& nums) {
        std::vector<long long> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                if (nums[i] != nums[j]) continue;
                out[i] += j - i;
                out[j] += j - i;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const o = a.map(() => 0); A.step('Compare all pairs.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const e = x === y; if (e) { o[i] += j - i; o[j] += j - i; } A.step(e ? `Equal at ${i} and ${j}: distance ${j - i} for both.` : `${x} and ${y} differ.`, A.arr('nums', a, { hl: { [i]: e ? 'ok' : 'cur', [j]: e ? 'ok' : 'cur' } }), A.arr('distances', o)); })); A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal numbers', '[1,3,1,1,2]', () => run([1, 3, 1, 1, 2]));
""",
        ),
        dict(
            name='Running count and sum per value',
            idea='From both sides, the distance to equal elements follows from their number and the sum of their indices.',
            approach=r"""
**Two passes.** Going from left to right, keep the number and the index sum of each value seen so far. The equal elements on the left contribute `count · i - sum`. A pass from the right adds `sum - count · i` for the right side.

* Time: **O(n)** — two passes.
* Space: **O(n)** — counts and sums per value.
""",
            code=r"""
class SumOfDistances {
    struct Seen {
        long long count = 0;
        long long indexSum = 0;
    };

public:
    std::vector<long long> distance(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<long long> out(n);
        for (int side = 0; side < 2; ++side) {
            MyHashMap<int, Seen> seen;
            for (int k = 0; k < n; ++k) {
                int i = side == 0 ? k : n - 1 - k;
                Seen& s = seen[nums[i]];
                out[i] += std::abs(s.count * i - s.indexSum);
                ++s.count;
                s.indexSum += i;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, o = a.map(() => 0); A.step('First from left to right.', A.arr('nums', a)); for (const d of [0, 1]) { const m = {}; if (d) A.step('Now from right to left.', A.arr('nums', a), A.arr('distances', o)); for (let k = 0; k < n; k++) { const i = d ? n - 1 - k : k, s = (m[a[i]] ||= [0, 0]), x = Math.abs(s[0] * i - s[1]); o[i] += x; A.step(s[0] ? `${a[i]} at ${i}: ${s[0]} equal ${d ? 'later' : 'earlier'} with index sum ${s[1]}, so |${s[0]} × ${i} − ${s[1]}| = ${x}.` : `${a[i]} at ${i}: nothing equal ${d ? 'later' : 'before'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((y, j) => [j, y === a[i] && (d ? j > i : j < i) ? 'ok' : ''])), [i]: 'cur' } }), A.arr('distances', o)); s[0]++; s[1] += i; } } A.step('Done.', A.arr('Result', o));
}
A.scenario('Three equal numbers', '[1,3,1,1,2]', () => run([1, 3, 1, 1, 2]));
A.scenario('Two values', '[2,5,2,5]', () => run([2, 5, 2, 5]));
""",
        ),
    ],
)
