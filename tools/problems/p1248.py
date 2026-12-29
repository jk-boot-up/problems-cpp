"""1248. Count Number of Nice Subarrays"""

PROBLEM = dict(
    num=1248,
    slug='count-number-of-nice-subarrays',
    title='Count Number of Nice Subarrays',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the number of contiguous subarrays with exactly `k` odd numbers.

**Example**
```
[1,1,2,1,1], k = 3           → 2
[2,4,6], k = 1               → 0
[2,2,2,1,2,2,1,2,2,2], k = 2 → 16
```

**Constraints**
* `1 <= nums.length <= 50000`, `1 <= k <= nums.length`
""",
    test=r"""
static NiceSubarrays solution;

TEST(examples) {
    expectEqual(2, solution.numberOfSubarrays({1, 1, 2, 1, 1}, 3));
    expectEqual(0, solution.numberOfSubarrays({2, 4, 6}, 1));
    expectEqual(16, solution.numberOfSubarrays({2, 2, 2, 1, 2, 2, 1, 2, 2, 2}, 2));
    expectEqual(3, solution.numberOfSubarrays({1, 3, 5}, 1));
}
""",
    versions=[
        dict(
            name='Extend every start',
            idea='Count odd numbers from each start.',
            approach=r"""
**Brute force.** Extend each start to the right; every end with exactly `k` odd numbers counts, and more than `k` ends the search.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**
""",
            code=r"""
class NiceSubarrays {
public:
    int numberOfSubarrays(const std::vector<int>& nums, int k) {
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int odd = 0;
            for (int j = i; j < std::ssize(nums) && odd <= k; ++j) {
                odd += nums[j] % 2;
                if (odd == k) ++total;
            }
        }
        return total;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  let t = 0; A.step('Extend each start.', A.arr('nums', a)); a.forEach((_, i) => { let o = 0, n = 0, j = i; for (; j < a.length; j++) { o += a[j] % 2; if (o > k) break; if (o === k) n++; } t += n; A.step(`Start ${i}: ${n} nice subarray${n === 1 ? '' : 's'}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: n ? 'ok' : 'cur' } }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[1,1,2,1,1], k = 3', () => run([1, 1, 2, 1, 1], 3));
""",
        ),
        dict(
            name='Prefix counts of odd numbers',
            idea='Two prefixes whose odd counts differ by k enclose a nice subarray.',
            approach=r"""
**Prefix sum.** `seen[c]` is how many prefixes contain `c` odd numbers. For a prefix with `odd` of them, every earlier prefix with `odd - k` gives one subarray.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the counts.
""",
            code=r"""
class NiceSubarrays {
public:
    int numberOfSubarrays(const std::vector<int>& nums, int k) {
        std::vector<int> seen(nums.size() + 1);
        seen[0] = 1;
        int odd = 0, total = 0;
        for (int x : nums) {
            odd += x % 2;
            if (odd >= k) total += seen[odd - k];
            ++seen[odd];
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, k) {
  const s = new Array(a.length + 1).fill(0); s[0] = 1; let o = 0, t = 0; A.step('Count prefixes by how many odd numbers they contain. The empty prefix has 0.', A.arr('nums', a), A.arr('seen', s)); a.forEach((x, i) => { o += x % 2; const n = o >= k ? s[o - k] : 0; t += n; s[o]++; A.step(`Prefix up to ${i} has ${o} odd. ${o >= k ? `Prefixes with ${o - k}: ${n}.` : `Fewer than ${k}.`}`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('seen', s, { hl: { [o]: 'cur', ...(o >= k ? { [o - k]: 'ok' } : {}) } }), A.vars({ total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Even numbers around', '[2,2,1,2,1,2], k = 2', () => run([2, 2, 1, 2, 1, 2], 2));
""",
        ),
        dict(
            name='Window with a count of starts',
            idea='Whenever the window holds k odd numbers, the even numbers before its first odd one give the number of possible starts.',
            approach=r"""
**Remember the starts.** When the `k`-th odd number enters, move the left end past the first odd one, counting the steps: these are all valid starts. Until the next odd number arrives, every further end has the same number of starts.

* Time: **O(n)** — both ends move right only.
* Space: **O(1)**
""",
            code=r"""
class NiceSubarrays {
public:
    int numberOfSubarrays(const std::vector<int>& nums, int k) {
        int left = 0, odd = 0, starts = 0, total = 0;
        for (int x : nums) {
            if (x % 2 == 1) {
                ++odd;
                starts = 0;
            }
            while (odd == k) {
                ++starts;
                if (nums[left++] % 2 == 1) --odd;
            }
            total += starts;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, k) {
  let l = 0, o = 0, s = 0, t = 0; A.step(`Look for windows with ${k} odd numbers.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, x % 2 ? 'alt' : ''])) })); a.forEach((x, i) => { if (x % 2) { o++; s = 0; } const b = l; while (o === k) { s++; if (a[l++] % 2) o--; } t += s; A.step(`${x} is ${x % 2 ? 'odd' : 'even'}. ${l > b ? `The ${k}th odd number is in: ${s} possible start${s > 1 ? 's' : ''} from ${b} to ${l - 1}.` : s ? `Same ${s} start${s > 1 ? 's' : ''} as before.` : 'Not enough odd numbers yet.'}`, A.arr('nums', a, { hl: { ...(s ? Object.fromEntries([...Array(s).keys()].map(d => [l - 1 - d, 'ok'])) : {}), [i]: 'cur' } }), A.vars({ starts: s, total: t })); });
  A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Even numbers around', '[2,2,1,2,1,2], k = 2', () => run([2, 2, 1, 2, 1, 2], 2));
A.scenario('LeetCode example', '[1,1,2,1,1], k = 3', () => run([1, 1, 2, 1, 1], 3));
""",
        ),
    ],
)
