"""2035. Partition Array Into Two Arrays to Minimize Sum Difference"""

PROBLEM = dict(
    num=2035,
    slug='partition-array-into-two-arrays-to-minimize-sum-difference',
    title='Partition Array Into Two Arrays to Minimize Sum Difference',
    diff='Hard',
    topic='Two Pointers',
    spec=r"""
Divide the `2n` integers of `nums` into two arrays of length `n` so that the absolute difference of their sums is as small as possible. Return that difference.

**Example**
```
[3,9,7,3]        → 2
[-36,36]         → 72
[2,-1,0,4,-2,-9] → 0
```

**Constraints**
* `1 <= n <= 15`, `-10^7 <= nums[i] <= 10^7`
""",
    test=r"""
static MinimumPartitionDifference solution;

TEST(examples) {
    expectEqual(2, solution.minimumDifference({3, 9, 7, 3}));
    expectEqual(72, solution.minimumDifference({-36, 36}));
    expectEqual(0, solution.minimumDifference({2, -1, 0, 4, -2, -9}));
    expectEqual(1, solution.minimumDifference({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
}
""",
    versions=[
        dict(
            name='Choose n numbers directly',
            idea='Go through the numbers and put each one in the first or the second array.',
            approach=r"""
**Brute force.** Give each number a plus or minus sign, with exactly `n` of each. The difference is the absolute value of the signed sum.

* Time: **O(4^n)** — nearly all ways to choose half of 2n numbers.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MinimumPartitionDifference {
public:
    int minimumDifference(const std::vector<int>& nums) {
        return choose(nums, 0, static_cast<int>(nums.size()) / 2, static_cast<int>(nums.size()) / 2, 0);
    }

private:
    int choose(const std::vector<int>& nums, int i, int plus, int minus, int diff) {
        if (i == std::ssize(nums)) return std::abs(diff);
        int best = INT_MAX;
        if (plus > 0) best = choose(nums, i + 1, plus - 1, minus, diff + nums[i]);
        if (minus > 0) best = std::min(best, choose(nums, i + 1, plus, minus - 1, diff - nums[i]));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length / 2; let best = Infinity; A.step(`Put ${n} numbers in each array, in every possible way.`, A.arr('nums', a));
  (function f(i, s, d) { if (i === a.length) { best = Math.min(best, Math.abs(d)); A.step(`{${a.filter((_, k) => s[k] > 0)}} and {${a.filter((_, k) => s[k] < 0)}}: difference ${Math.abs(d)}.`, A.arr('nums', a, { hl: Object.fromEntries(s.map((x, k) => [k, x > 0 ? 'sel' : 'alt'])) }), A.vars({ best })); return; } if (s.filter(x => x > 0).length < n) f(i + 1, [...s, 1], d + a[i]); if (s.filter(x => x < 0).length < n) f(i + 1, [...s, -1], d - a[i]); })(0, [], 0);
  A.step(`Smallest difference: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Four numbers', '[3,9,7,3]', () => run([3, 9, 7, 3]));
""",
        ),
        dict(
            name='Meet in the middle',
            idea='Split the input into two halves, list the subset sums of each by size, and pair them up.',
            approach=r"""
**Half and half.** Choosing `k` numbers from the left half means choosing `n - k` from the right half. For each `k`, list the sums of both kinds. The chosen total should be as close as possible to half of everything: sort both lists and move two pointers
towards each other.

* Time: **O(n · 2^n)** — subset sums and sorting of 2^n values per half.
* Space: **O(2^n)** — the sums.
""",
            code=r"""
class MinimumPartitionDifference {
public:
    int minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 2, total = 0;
        for (int x : nums) total += x;
        std::vector<std::vector<int>> left = sums(nums, 0, n);
        std::vector<std::vector<int>> right = sums(nums, n, n);
        int best = INT_MAX;
        for (int k = 0; k <= n; ++k) {
            std::vector<int>& a = left[k];
            std::vector<int>& b = right[n - k];
            std::sort(a.begin(), a.end());
            std::sort(b.begin(), b.end());
            for (int i = 0, j = std::ssize(b) - 1; i < std::ssize(a) && j >= 0;) {
                int diff = 2 * (a[i] + b[j]) - total;
                best = std::min(best, std::abs(diff));
                if (diff < 0) ++i;
                else --j;
            }
        }
        return best;
    }

private:
    std::vector<std::vector<int>> sums(const std::vector<int>& nums, int from, int n) {
        std::vector<std::vector<int>> bySize(n + 1);
        std::vector<int> sum(1 << n);
        bySize.front().push_back(0);
        for (int mask = 1; mask < 1 << n; ++mask) {
            sum[mask] = sum[mask & (mask - 1)] + nums[from + std::countr_zero(static_cast<unsigned>(mask))];
            bySize[std::popcount(static_cast<unsigned>(mask))].push_back(sum[mask]);
        }
        return bySize;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length / 2, T = a.reduce((x, y) => x + y), S = h => { const r = Array.from({ length: n + 1 }, () => []); for (let m = 0; m < 1 << n; m++) { let s = 0, c = 0; h.forEach((x, i) => { if (m >> i & 1) { s += x; c++; } }); r[c].push(s); } return r.map(x => x.sort((p, q) => p - q)); }, L = S(a.slice(0, n)), R = S(a.slice(n)); let best = Infinity;
  A.step(`Total ${T}. One array should come close to ${T / 2}.`, A.arr('nums', a, { range: [0, n - 1] })); A.step('Subset sums of each half, grouped by how many numbers are used.', A.map('left half', Object.fromEntries(L.map((x, i) => [`${i} numbers`, x]))), A.map('right half', Object.fromEntries(R.map((x, i) => [`${i} numbers`, x]))));
  for (let k = 0; k <= n; k++) for (let i = 0, j = R[n - k].length - 1; i < L[k].length && j >= 0;) { const d = 2 * (L[k][i] + R[n - k][j]) - T; best = Math.min(best, Math.abs(d)); A.step(`${k} from the left, ${n - k} from the right: ${L[k][i]} + ${R[n - k][j]} gives difference ${Math.abs(d)}. ${d < 0 ? 'Too small: next larger on the left.' : 'Large enough: next smaller on the right.'}`, A.arr(`left sums of ${k}`, L[k], { hl: { [i]: 'cur' } }), A.arr(`right sums of ${n - k}`, R[n - k], { hl: { [j]: 'cur' } }), A.vars({ best })); if (d < 0) i++; else j--; }
  A.step(`Smallest difference: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Four numbers', '[3,9,7,3]', () => run([3, 9, 7, 3]));
A.scenario('Perfect split', '[2,-1,0,4,-2,-9]', () => run([2, -1, 0, 4, -2, -9]));
""",
        ),
    ],
)
