"""493. Reverse Pairs"""

PROBLEM = dict(
    num=493,
    slug='reverse-pairs',
    title='Reverse Pairs',
    diff='Hard',
    topic='Divide & Conquer',
    spec=r"""
Return the number of pairs `i < j` with `nums[i] > 2 * nums[j]`.

**Example**
```
[1,3,2,3,1] → 2
[2,4,3,5,1] → 3
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, values fit in `int`
""",
    test=r"""
static ReversePairs solution;

TEST(examples) {
    expectEqual(2, solution.reversePairs({1, 3, 2, 3, 1}));
    expectEqual(3, solution.reversePairs({2, 4, 3, 5, 1}));
    expectEqual(0, solution.reversePairs({2147483647, 2147483647, 2147483647}));
    expectEqual(1, solution.reversePairs({-5, -5}));
    expectEqual(0, solution.reversePairs({7}));
}
""",
    versions=[
        dict(
            name='All pairs',
            idea='Test the condition for every pair.',
            approach=r"""
**Brute force.** Two nested loops over `i < j`, with `long long` arithmetic.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                if (nums[i] > 2LL * nums[j]) ++pairs;
        return pairs;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let t = 0; A.step('Test all pairs.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const ok = x > 2 * y; if (ok) t++; A.step(`${x} ${ok ? '>' : '≤'} 2 × ${y}.`, A.arr('nums', a, { hl: { [i]: 'cur', [j]: ok ? 'ok' : 'bad' } }), A.vars({ pairs: t })); })); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
""",
        ),
        dict(
            name='Fenwick tree over sorted values',
            idea='Scan from the left and ask how many earlier numbers are larger than twice the current one.',
            approach=r"""
**Rank the values.** Sort a copy to get ranks. For each number, find the first rank whose value exceeds `2 * nums[j]`; the tree tells how many of the earlier numbers have at least this rank. Then add the number itself.

* Time: **O(n log n)** — a binary search and tree operations per number.
* Space: **O(n)** — sorted copy and tree.
""",
            code=r"""
class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        int n = std::ssize(nums), pairs = 0;
        std::vector<int> sorted = nums;
        std::vector<int> tree(n + 1);
        std::sort(sorted.begin(), sorted.end());
        for (int j = 0; j < n; ++j) {
            pairs += j - sum(tree, firstAbove(sorted, 2LL * nums[j]));
            for (int i = firstAbove(sorted, nums[j] - 1LL) + 1; i <= n; i += i & -i) ++tree[i];
        }
        return pairs;
    }

private:
    /** The number of values that are at most x. */
    int firstAbove(const std::vector<int>& sorted, long long x) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] > x) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    int sum(const std::vector<int>& tree, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), c = s.map(() => 0); let t = 0; A.step('Sorted values are the slots; the tree counts numbers seen so far.', A.arr('nums', a), A.arr('values', s), A.arr('seen', c)); a.forEach((x, j) => { const k = s.findIndex(v => v > 2 * x), n = k < 0 ? 0 : c.slice(k).reduce((p, q) => p + q, 0); t += n; A.step(`${x}: earlier numbers above ${2 * x}: ${n}.`, A.arr('nums', a, { hl: { [j]: 'cur' } }), A.arr('values', s, k < 0 ? {} : { range: [k, s.length - 1] }), A.arr('seen', c, k < 0 ? {} : { range: [k, s.length - 1] }), A.vars({ pairs: t })); c[s.indexOf(x)]++; }); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
""",
        ),
        dict(
            name='Merge sort with counting',
            idea='When both halves are sorted, one pointer counts for each left number how many right ones are less than half of it.',
            approach=r"""
**Count before merging.** Pairs lie within the left half, within the right half, or across. For the cross pairs, both halves are already sorted: as the left number grows, the pointer into the right half only moves forward. Then merge as usual. `2 * nums[j]` needs `long long`.

* Time: **O(n log n)** — log n levels with linear work.
* Space: **O(n)** — the buffer for merging.
""",
            code=r"""
class ReversePairs {
public:
    int reversePairs(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> buffer(nums.size());
        return sort(a, buffer, 0, static_cast<int>(nums.size()));
    }

private:
    int sort(std::vector<int>& a, std::vector<int>& buffer, int from, int to) {
        if (to - from < 2) return 0;
        int mid = std::midpoint(from, to);
        int pairs = sort(a, buffer, from, mid) + sort(a, buffer, mid, to);
        for (int i = from, j = mid; i < mid; ++i) {
            while (j < to && a[i] > 2LL * a[j]) ++j;
            pairs += j - mid;
        }
        for (int k = from, i = from, j = mid; k < to; ++k)
            buffer[k] = j == to || (i < mid && a[i] <= a[j]) ? a[i++] : a[j++];
        std::copy_n(buffer.begin() + from, to - from, a.begin() + from);
        return pairs;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice(); let t = 0; A.step('Split, sort both halves, and count cross pairs before merging.', A.arr('nums', a)); const f = (l, r) => { if (r - l < 2) return; const m = (l + r) >> 1; f(l, m); f(m, r); let j = m, c = 0; const s = []; for (let i = l; i < m; i++) { while (j < r && a[i] > 2 * a[j]) j++; c += j - m; s.push(`${a[i]}: ${j - m}`); } t += c; A.step(`Left [${a.slice(l, m)}], right [${a.slice(m, r)}]. Partners less than half: ${s.join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, i >= l && i < m ? 'cur' : i >= m && i < r ? 'alt' : ''])) }), A.vars({ pairs: t })); a.splice(l, r - l, ...a.slice(l, r).sort((x, y) => x - y)); A.step('Merge the halves.', A.arr('nums', a, { range: [l, r - 1] }), A.vars({ pairs: t })); }; f(0, a.length); A.step(`${t} reverse pairs.`, A.text('Result', t, 'ok'));
}
A.scenario('LeetCode example', '[2,4,3,5,1]', () => run([2, 4, 3, 5, 1]));
A.scenario('Negative numbers', '[-1,-3,4,1]', () => run([-1, -3, 4, 1]));
""",
        ),
    ],
)
