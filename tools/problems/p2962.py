"""2962. Count Subarrays Where Max Element Appears at Least K Times"""

PROBLEM = dict(
    num=2962,
    slug='count-subarrays-where-max-element-appears-at-least-k-times',
    title='Count Subarrays Where Max Element Appears at Least K Times',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the number of subarrays that contain the maximum of the whole array at least `k` times.

**Example**
```
[1,3,2,3,3], k = 2 → 6
[1,4,2,1], k = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MaximumAtLeastK solution;

TEST(examples) {
    expectEqual(6LL, solution.countSubarrays({1, 3, 2, 3, 3}, 2));
    expectEqual(0LL, solution.countSubarrays({1, 4, 2, 1}, 3));
    expectEqual(6LL, solution.countSubarrays({5, 5, 5}, 1));
}
""",
    versions=[
        dict(
            name='List of the positions',
            idea='Store where the maximum occurs and read the k-th last position.',
            approach=r"""
**Direct access.** If the maximum occurred `c >= k` times up to index `i`, the start must not be after `positions[c - k]`. This gives `positions[c - k] + 1` valid starts.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the positions.
""",
            code=r"""
class MaximumAtLeastK {
public:
    long long countSubarrays(const std::vector<int>& nums, int k) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> positions;
        long long total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] == max) positions.push_back(i);
            if (std::ssize(positions) >= k) total += positions[std::ssize(positions) - k] + 1;
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k) {
  const M = Math.max(...a), P = []; let t = 0; A.step(`Collect the positions of ${M}.`, A.arr('nums', a), A.arr('positions', P)); a.forEach((x, i) => { if (x === M) P.push(i); const o = P.length >= k, p = P[P.length - k]; if (o) t += p + 1; A.step(`End ${i}: ${o ? `start at ${p} or earlier, ${p + 1} possibilit${p ? 'ies' : 'y'}` : 'not enough maxima yet'}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...(o ? { [p]: 'ok' } : {}) } }), A.arr('positions', P, { hl: { [P.length - k]: 'ok' } }), A.vars({ total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, t ? 'ok' : 'bad'));
}
A.scenario('Two maxima needed', '[1,3,2,3,3]', () => run([1, 3, 2, 3, 3], 2));
""",
        ),
        dict(
            name='Count the valid starts',
            idea='For each end, all starts before the k-th last maximum are valid.',
            approach=r"""
**The left border marks the first invalid start.** Move `from` to the right as long as the window has `k` maxima. Afterwards, exactly the starts `0 … from - 1` give subarrays with at least `k` maxima that end here.

* Time: **O(n)** — both pointers only move forward.
* Space: **O(1)**
""",
            code=r"""
class MaximumAtLeastK {
public:
    long long countSubarrays(const std::vector<int>& nums, int k) {
        int max = 0, inside = 0, from = 0;
        for (int x : nums) max = std::max(max, x);
        long long total = 0;
        for (int x : nums) {
            if (x == max) ++inside;
            while (inside == k)
                if (nums[from++] == max) --inside;
            total += from;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, k) {
  const M = Math.max(...a); let c = 0, f = 0, t = 0; A.step(`The maximum is ${M}. It must occur ${k} time${k > 1 ? 's' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, x === M ? 'alt' : ''])) })); a.forEach((x, i) => { if (x === M) c++; while (c === k) if (a[f++] === M) c--; t += f; A.step(`End ${i}: ${f ? `the starts 0 to ${f - 1} are valid` : 'no start is valid'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(f).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ 'valid starts': f, total: t })); }); A.step(`${t} subarrays.`, A.text('Result', t, t ? 'ok' : 'bad'));
}
A.scenario('Two maxima needed', '[1,3,2,3,3]', () => run([1, 3, 2, 3, 3], 2));
A.scenario('Longer example', '[4,1,4,4,2,4]', () => run([4, 1, 4, 4, 2, 4], 3));
""",
        ),
    ],
)
