"""698. Partition to K Equal Sum Subsets"""

PROBLEM = dict(
    num=698,
    slug='partition-to-k-equal-sum-subsets',
    title='Partition to K Equal Sum Subsets',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Return whether `nums` can be divided into `k` non-empty subsets with equal sums.

**Example**
```
[4,3,2,3,5,2,1], k = 4 → true
[1,2,3,4], k = 3       → false
```

**Constraints**
* `1 <= k <= nums.length <= 16`
""",
    test=r"""
static PartitionKSubsets solution;

TEST(examples) {
    expectTrue(solution.canPartitionKSubsets({4, 3, 2, 3, 5, 2, 1}, 4));
    expectFalse(solution.canPartitionKSubsets({1, 2, 3, 4}, 3));
    expectTrue(solution.canPartitionKSubsets({2, 2, 2, 2}, 2));
    expectFalse(solution.canPartitionKSubsets({1, 1, 1, 6}, 3));
    expectTrue(solution.canPartitionKSubsets({5}, 1));
}
""",
    versions=[
        dict(
            name='Backtracking into k buckets',
            idea='Place the numbers from the largest to the smallest into any bucket with room.',
            approach=r"""
**Put each number somewhere.** Large numbers first fail early. If a bucket with the same content was already tried, skip it.

* Time: **O(k^n)** — up to `k` buckets for each number.
* Space: **O(n + k)** — recursion and buckets.
""",
            code=r"""
class PartitionKSubsets {
public:
    bool canPartitionKSubsets(const std::vector<int>& nums, int k) {
        int sum = 0;
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        std::vector<int> bucket(k);
        return place(sorted, static_cast<int>(sorted.size()) - 1, bucket, sum / k);
    }

private:
    bool place(const std::vector<int>& nums, int i, std::vector<int>& bucket, int target) {
        if (i < 0) return true;
        for (int b = 0; b < std::ssize(bucket); ++b) {
            if (bucket[b] + nums[i] > target || (b > 0 && bucket[b] == bucket[b - 1])) continue;
            bucket[b] += nums[i];
            if (place(nums, i - 1, bucket, target)) return true;
            bucket[b] -= nums[i];
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => y - x); const T = a.reduce((x, y) => x + y) / k, B = Array.from({ length: k }, () => []), sm = b => b.reduce((x, y) => x + y, 0); const V = (i, hl) => [A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map(`buckets of ${T}`, Object.fromEntries(B.map((b, j) => [`bucket ${j + 1}`, b.slice()])))]; A.step(`Fill ${k} buckets up to ${T}, largest numbers first.`, V(-1)); const f = i => { if (i === a.length) return true; for (let b = 0; b < k; b++) { if (sm(B[b]) + a[i] > T || (b && sm(B[b]) === sm(B[b - 1]))) continue; B[b].push(a[i]); A.step(`${a[i]} goes into bucket ${b + 1}, now ${sm(B[b])}.`, V(i)); if (f(i + 1)) return true; B[b].pop(); } A.step(`${a[i]} fits nowhere: go back.`, V(i)); return false; }; const r = f(0); A.step(r ? 'Every bucket is full.' : 'No arrangement works.', V(-1), A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Four buckets', '[4,3,2,3,5,2,1], k = 4', () => run([4, 3, 2, 3, 5, 2, 1], 4));
A.scenario('Impossible', '[6,1,1,1], k = 3', () => run([6, 1, 1, 1], 3));
""",
        ),
        dict(
            name='Bitmask DP',
            idea='Fill the subsets one after another; the numbers used so far already tell how full the current one is.',
            approach=r"""
**A set of used numbers is enough.** If a set of numbers can be placed by filling subsets in turn, the current subset holds `sum % target`. `fill[mask]` stores that value, or -1 if the mask cannot be reached. Add any unused number that does not overflow the current subset.

* Time: **O(n · 2^n)** — each mask with each number.
* Space: **O(2^n)** — one entry per mask.
""",
            code=r"""
class PartitionKSubsets {
public:
    bool canPartitionKSubsets(const std::vector<int>& nums, int k) {
        int sum = 0, n = std::ssize(nums);
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int target = sum / k;
        std::vector<int> fill(1 << n, -1);
        fill[0] = 0;
        for (int mask = 0; mask < 1 << n; ++mask) {
            if (fill[mask] < 0) continue;
            for (int i = 0; i < n; ++i)
                if (((mask >> i) & 1) == 0 && fill[mask] + nums[i] <= target)
                    fill[mask | (1 << i)] = (fill[mask] + nums[i]) % target;
        }
        return fill[(1 << n) - 1] == 0;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, S = a.reduce((x, y) => x + y), T = S / k; A.step(`Sum ${S} in ${k} parts: ${Number.isInteger(T) ? `each must have ${T}` : 'not divisible'}.`, A.arr('nums', a)); if (S % k) { A.step('No equal parts are possible.', A.vars({ sum: S, k })); A.step('No search is needed.', A.vars({ remainder: S % k })); A.step('Impossible.', A.text('Result', 'false', 'bad')); return; } const f = new Array(1 << n).fill(-1); f[0] = 0; const set = m => `{${a.filter((_, i) => m >> i & 1)}}`; for (let m = 0; m < 1 << n; m++) { if (f[m] < 0) continue; const nx = []; for (let i = 0; i < n; i++) if (!(m >> i & 1) && f[m] + a[i] <= T) { f[m | 1 << i] = (f[m] + a[i]) % T; nx.push(a[i]); } if (m < (1 << n) - 1) A.step(`Used ${set(m)}: the current part holds ${f[m]}. ${nx.length ? `Can add ${nx.join(', ')}.` : 'Nothing fits: dead end.'}`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, m >> i & 1 ? 'sel' : f[m] + x <= T ? 'ok' : 'bad'])) }), A.vars({ mask: m.toString(2).padStart(n, '0'), 'in current part': f[m] })); } const r = f.at(-1) === 0; A.step(r ? 'All numbers can be used.' : 'The full set is never reached.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Two equal parts', '[2,1,3,4], k = 2', () => run([2, 1, 3, 4], 2));
A.scenario('Sum fits, numbers do not', '[1,1,1,6], k = 3', () => run([1, 1, 1, 6], 3));
""",
        ),
    ],
)
