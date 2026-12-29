"""930. Binary Subarrays With Sum"""

PROBLEM = dict(
    num=930,
    slug='binary-subarrays-with-sum',
    title='Binary Subarrays With Sum',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return how many non-empty subarrays of a binary array have the sum `goal`.

**Example**
```
[1,0,1,0,1], goal = 2 → 4
[0,0,0,0,0], goal = 0 → 15
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
""",
    test=r"""
static BinarySubarraysWithSum solution;

TEST(examples) {
    expectEqual(4, solution.numSubarraysWithSum({1, 0, 1, 0, 1}, 2));
    expectEqual(15, solution.numSubarraysWithSum({0, 0, 0, 0, 0}, 0));
    expectEqual(0, solution.numSubarraysWithSum({0, 0}, 1));
    expectEqual(4, solution.numSubarraysWithSum({0, 1, 0, 0}, 0));
}
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Extend every start and count the matching sums.',
            approach=r"""
**Brute force.** For each start, add elements one by one; stop once the sum is larger than `goal`.

* Time: **O(n²)** — all start and end pairs.
* Space: **O(1)**
""",
            code=r"""
class BinarySubarraysWithSum {
public:
    int numSubarraysWithSum(const std::vector<int>& nums, int goal) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums) && sum <= goal; ++j) {
                sum += nums[j];
                if (sum == goal) ++count;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, g) {
  let c = 0; A.step('Extend every start to the right.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { let s = 0; for (let j = i; j < a.length && s <= g; j++) { s += a[j]; if (s === g) c++; A.step(`From ${i} to ${j}: sum ${s}${s === g ? ', count it' : ''}.`, A.arr('nums', a, { range: [i, j], hl: { [j]: s === g ? 'ok' : s > g ? 'bad' : 'cur' } }), A.vars({ count: c })); } } A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
""",
        ),
        dict(
            name='Prefix sums',
            idea='Count how often each prefix sum has occurred so far.',
            approach=r"""
**Matching prefixes.** A subarray ending here has the sum `goal` if a former prefix sum equals `sum - goal`. Prefix sums are at most `n`, so an array holds the counts.

* Time: **O(n)** — one pass.
* Space: **O(n)** — counts of prefix sums.
""",
            code=r"""
class BinarySubarraysWithSum {
public:
    int numSubarraysWithSum(const std::vector<int>& nums, int goal) {
        std::vector<int> seen(nums.size() + 1);
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            if (sum >= goal) count += seen[sum - goal];
            ++seen[sum];
        }
        return count;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, g) {
  const s = new Array(a.length + 1).fill(0); s[0] = 1; let t = 0, c = 0; A.step('The empty prefix has the sum 0.', A.arr('nums', a), A.arr('how often each prefix sum occurred', s)); a.forEach((x, i) => { t += x; const n = t >= g ? s[t - g] : 0; c += n; s[t]++; A.step(`Prefix sum ${t}: ${t >= g ? `${n} earlier prefix${n === 1 ? '' : 'es'} with the sum ${t - g}` : 'still below the goal'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('how often each prefix sum occurred', s, { hl: { ...(t >= g ? { [t - g]: 'ok' } : {}), [t]: 'sel' } }), A.vars({ count: c })); }); A.step(`${c} subarrays.`, A.text('Result', c, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
""",
        ),
        dict(
            name='At most goal minus at most goal − 1',
            idea='Counting subarrays with a sum of at most k is a plain sliding window; two such counts give the exact number.',
            approach=r"""
**Difference of two counts.** With a window whose sum is at most `k`, each right end contributes as many subarrays as the window is long. `atMost(goal) - atMost(goal - 1)` leaves exactly those with sum `goal`.

* Time: **O(n)** — two passes with a window.
* Space: **O(1)**
""",
            code=r"""
class BinarySubarraysWithSum {
public:
    int numSubarraysWithSum(const std::vector<int>& nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);
    }

private:
    int atMost(const std::vector<int>& nums, int k) {
        if (k < 0) return 0;
        int count = 0, sum = 0;
        for (int from = 0, to = 0; to < std::ssize(nums); ++to) {
            sum += nums[to];
            while (sum > k) sum -= nums[from++];
            count += to - from + 1;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a, g) {
  const M = k => { let c = 0, s = 0, f = 0; if (k < 0) { A.step('A sum below 0 is impossible: 0 subarrays.', A.arr('nums', a)); return 0; } a.forEach((x, t) => { s += x; while (s > k) s -= a[f++]; c += t - f + 1; A.step(`At most ${k}, ending at ${t}: ${t - f + 1} subarray${t - f === 0 ? '' : 's'}.`, A.arr('nums', a, { range: [f, t], hl: { [t]: 'cur' } }), A.vars({ sum: s, count: c })); }); return c; }; A.step(`Count sums up to ${g}, then sums up to ${g - 1}.`, A.arr('nums', a)); const p = M(g), q = M(g - 1); A.step(`${p} − ${q} = ${p - q}.`, A.text('Result', p - q, 'ok'));
}
A.scenario('Ones and zeros', '[1,0,1,0,1], goal = 2', () => run([1, 0, 1, 0, 1], 2));
A.scenario('Goal zero', '[0,1,0,0], goal = 0', () => run([0, 1, 0, 0], 0));
""",
        ),
    ],
)
