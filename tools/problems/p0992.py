"""992. Subarrays with K Different Integers"""

PROBLEM = dict(
    num=992,
    slug='subarrays-with-k-different-integers',
    title='Subarrays with K Different Integers',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
Return the number of contiguous subarrays of `nums` that contain **exactly** `k` different integers.

**Example**
```
[1,2,1,2,3], k = 2 → 7
[1,2,1,3,4], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i], k <= nums.length`
""",
    test=r"""
static SubarraysKDistinct solution;

TEST(examples) {
    expectEqual(7, solution.subarraysWithKDistinct({1, 2, 1, 2, 3}, 2));
    expectEqual(3, solution.subarraysWithKDistinct({1, 2, 1, 3, 4}, 3));
    expectEqual(1, solution.subarraysWithKDistinct({1}, 1));
    expectEqual(6, solution.subarraysWithKDistinct({2, 2, 2}, 1));
}
""",
    versions=[
        dict(
            name='Extend every start',
            idea='From each start, extend to the right and count while the number of distinct values equals k.',
            approach=r"""
**Brute force.** For each start, keep a set of seen values while moving the end. Count when it holds exactly `k` values and stop once it holds more.

* Time: **O(n²)** — every start and end.
* Space: **O(n)** — the seen marks.
""",
            code=r"""
class SubarraysKDistinct {
public:
    int subarraysWithKDistinct(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::vector<bool> seen(nums.size() + 1);
            int distinct = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                if (!seen[nums[j]]) {
                    seen[nums[j]] = true;
                    ++distinct;
                }
                if (distinct > k) break;
                if (distinct == k) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  let t = 0; A.step(`From each start, extend until there are more than ${k} distinct values.`, A.arr('nums', a));
  a.forEach((_, i) => { const s = new Set(); let j = i, n = 0; for (; j < a.length; j++) { s.add(a[j]); if (s.size > k) break; if (s.size === k) n++; } t += n; A.step(`Start ${i}: ${n} good subarray${n === 1 ? '' : 's'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur', ...(j < a.length ? { [j]: 'bad' } : {}) } }), A.vars({ total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two distinct values', '[1,2,1,2,3], k = 2', () => run([1, 2, 1, 2, 3], 2));
""",
        ),
        dict(
            name='At most k minus at most k − 1',
            idea='Counting "exactly k distinct" is hard to slide, but "at most k" is easy: subtract the two counts.',
            approach=r"""
**Exactly = at most − at most.** For a fixed right end, the smallest left end with at most `k` distinct values only moves right, and every start from there on is
valid: that adds `right - left + 1` subarrays. Run this for `k` and for `k - 1`; the difference is the count with exactly `k`.

* Time: **O(n)** — two sliding passes.
* Space: **O(n)** — a counter per value.
""",
            code=r"""
class SubarraysKDistinct {
public:
    int subarraysWithKDistinct(const std::vector<int>& nums, int k) { return atMost(nums, k) - atMost(nums, k - 1); }

private:
    int atMost(const std::vector<int>& nums, int k) {
        std::vector<int> count(nums.size() + 1);
        int left = 0, distinct = 0, total = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            if (count[nums[right]]++ == 0) ++distinct;
            while (distinct > k)
                if (--count[nums[left++]] == 0) --distinct;
            total += right - left + 1;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, k) {
  const most = K => { const c = {}; let l = 0, t = 0; a.forEach((v, r) => { c[v] = (c[v] || 0) + 1; while (Object.keys(c).length > K) { if (!--c[a[l]]) delete c[a[l]]; l++; } t += r - l + 1; A.step(l > r ? `At most ${K}: no valid window ends at index ${r}.` : `At most ${K} distinct: ending at index ${r}, any start from ${l} works, adding ${r - l + 1}.`, A.arr('nums', a, { range: [l, r], hl: { [r]: 'cur' } }), A.map('counts in window', c), A.vars({ [`at most ${K}`]: t })); }); return t; };
  A.step(`Count windows with at most ${k} distinct values, then with at most ${k - 1}.`, A.arr('nums', a)); const x = most(k), y = most(k - 1);
  A.step(`Exactly ${k}: ${x} − ${y} = ${x - y}.`, A.text('Result', x - y, 'ok'));
}
A.scenario('Two distinct values', '[1,2,1,2,3], k = 2', () => run([1, 2, 1, 2, 3], 2));
A.scenario('Three distinct values', '[1,2,1,3,4], k = 3', () => run([1, 2, 1, 3, 4], 3));
""",
        ),
    ],
)
