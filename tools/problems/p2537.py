"""2537. Count the Number of Good Subarrays"""

PROBLEM = dict(
    num=2537,
    slug='count-the-number-of-good-subarrays',
    title='Count the Number of Good Subarrays',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
A subarray is good if it contains at least `k` pairs of equal elements at different indices. Return the number of good subarrays.

**Example**
```
[1,1,1,1,1], k = 10    → 1
[3,1,4,3,2,2,4], k = 2 → 4
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static GoodSubarraysWithPairs solution;

TEST(examples) {
    expectEqual(1LL, solution.countGood({1, 1, 1, 1, 1}, 10));
    expectEqual(4LL, solution.countGood({3, 1, 4, 3, 2, 2, 4}, 2));
    expectEqual(0LL, solution.countGood({1, 2, 3}, 1));
    expectEqual(3LL, solution.countGood({1, 1, 1}, 1));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='For each start, find the first end with enough pairs; all later ends count too.',
            approach=r"""
**Brute force with a shortcut.** Extending never loses pairs, so after the first good end `j` there are `n - j` good subarrays for this start.

* Time: **O(n²)** — a scan per start.
* Space: **O(n)** — the counts.
""",
            code=r"""
class GoodSubarraysWithPairs {
public:
    long long countGood(const std::vector<int>& nums, int k) {
        long long good = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            long long pairs = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                pairs += (++count[nums[j]]) - 1;
                if (pairs < k) continue;
                good += std::ssize(nums) - j;
                break;
            }
        }
        return good;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  let g = 0; const n = a.length; A.step(`For each start, extend until there are ${k} pairs.`, A.arr('nums', a)); for (let i = 0; i < n; i++) { const c = {}; let p = 0, j = i; for (; j < n; j++) { p += c[a[j]] || 0; c[a[j]] = (c[a[j]] || 0) + 1; if (p >= k) break; } if (j < n) g += n - j; A.step(j < n ? `From ${i}: ${k} pairs at end ${j}, so ${n - j} good subarray${n - j > 1 ? 's' : ''}.` : `From ${i}: only ${p} pair${p === 1 ? '' : 's'} up to the end.`, A.arr('nums', a, { range: [i, Math.min(j, n - 1)], hl: j < n ? { [j]: 'ok' } : {} }), A.vars({ good: g })); } A.step(`${g} good subarrays.`, A.text('Result', g, 'ok'));
}
A.scenario('Three different values', 'k = 2', () => run([3, 1, 4, 3, 2, 2, 4], 2));
""",
        ),
        dict(
            name='Smallest window with k pairs',
            idea='If a window has enough pairs, every longer one that starts further left has them too.',
            approach=r"""
**Count by the right end.** A new element `x` forms `count(x)` new pairs. While the window has at least `k` pairs, remove elements on the left. After that, all starts before `from` belong to good subarrays: add `from`.

* Time: **O(n)** — both ends move only forward.
* Space: **O(n)** — the counts.
""",
            code=r"""
class GoodSubarraysWithPairs {
public:
    long long countGood(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        long long pairs = 0, good = 0;
        int from = 0;
        for (int x : nums) {
            pairs += (++count[x]) - 1;
            while (pairs >= k) pairs -= --count[nums[from++]];
            good += from;
        }
        return good;
    }
};
""",
            trace=r"""
function run(a, k) {
  const c = {}; let p = 0, g = 0, f = 0; A.step(`Look for subarrays with at least ${k} pairs.`, A.arr('nums', a)); a.forEach((x, i) => { const n = c[x] || 0; c[x] = n + 1; p += n; const o = f, P = p; while (p >= k) { const y = a[f++]; c[y]--; p -= c[y]; } g += f; A.step(`Add ${x}: ${n} new pair${n === 1 ? '' : 's'}, ${P} in total. ${f > o ? `Remove ${f - o} on the left until fewer than ${k} remain. ` : ''}${f ? `${f} start${f > 1 ? 's' : ''} give${f > 1 ? '' : 's'} a good subarray.` : 'No good subarray ends here.'}`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(f).keys()].map(j => [j, 'ok'])), [i]: 'cur' }, range: f <= i ? [f, i] : undefined }), A.map('count in the window', Object.fromEntries(Object.entries(c).filter(e => e[1]))), A.vars({ pairs: p, good: g })); }); A.step(`${g} good subarrays.`, A.text('Result', g, 'ok'));
}
A.scenario('Three different values', 'k = 2', () => run([3, 1, 4, 3, 2, 2, 4], 2));
A.scenario('Equal numbers', 'k = 3', () => run([1, 1, 1, 1, 1], 3));
""",
        ),
    ],
)
