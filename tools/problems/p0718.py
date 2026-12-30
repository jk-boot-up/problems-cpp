"""718. Maximum Length of Repeated Subarray"""

PROBLEM = dict(
    num=718,
    slug='maximum-length-of-repeated-subarray',
    title='Maximum Length of Repeated Subarray',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return the largest length of a subarray that occurs in both `nums1` and `nums2`.

**Example**
```
[1,2,3,2,1], [3,2,1,4,7] → 3   ([3,2,1])
[0,0,0,0,0], [0,0,0,0,0] → 5
```

**Constraints**
* `1 <= lengths <= 1000`, `0 <= values <= 100`
""",
    test=r"""
static LongestRepeatedSubarray solution;

TEST(examples) {
    expectEqual(3, solution.findLength({1, 2, 3, 2, 1}, {3, 2, 1, 4, 7}));
    expectEqual(5, solution.findLength({0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}));
    expectEqual(0, solution.findLength({1}, {2}));
    expectEqual(2, solution.findLength({0, 1, 1, 1, 1}, {1, 0, 1, 0, 1}));
}
""",
    versions=[
        dict(
            name='DP over end positions',
            idea='The common ending at two positions is one longer than the one before both.',
            approach=r"""
**Common suffixes.** `length[j]` is the length of the longest common part that ends at `nums1[i]` and `nums2[j]`: 0 if they differ, otherwise one more than for `i - 1` and `j - 1`. Going through `j` from the right allows a single row.

* Time: **O(m · n)** — all pairs of positions.
* Space: **O(n)** — one row.
""",
            code=r"""
class LongestRepeatedSubarray {
public:
    int findLength(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> length(nums2.size() + 1);  // length[j + 1] belongs to nums2[j]
        int best = 0;
        for (int x : nums1) {
            for (int j = std::ssize(nums2) - 1; j >= 0; --j) {
                length[j + 1] = x == nums2[j] ? length[j] + 1 : 0;
                best = std::max(best, length[j + 1]);
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const G = a.map(() => b.map(() => '')); let m = 0; A.step('Row: element of nums1. Column: element of nums2.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const h = {}; b.forEach((y, j) => { G[i][j] = x === y ? 1 + (i && j ? G[i - 1][j - 1] : 0) : 0; if (G[i][j]) h[`${i},${j}`] = 'ok'; m = Math.max(m, G[i][j]); }); A.step(`nums1[${i}] = ${x}: each match extends the value on the upper left diagonal.`, A.arr('nums2', b), A.grid('common length ending here', G, { hl: h }), A.vars({ best: m })); }); A.step(`Largest length: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three in common', '5 and 5 numbers', () => run([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]));
""",
        ),
        dict(
            name='Binary search with rolling hash',
            idea='If a common subarray of length L exists, shorter ones exist too, so the length can be searched.',
            approach=r"""
**Search the length.** For a length, compute a hash for every window of the first array; moving the window by one updates the hash in constant time. Look up the window hashes of the second array. Equal hashes are confirmed by comparing the elements.

* Time: **O((m + n) log min(m, n))** — expected; one pass over both arrays per tested length.
* Space: **O(m)** — the hashes of the first array.
""",
            code=r"""
class LongestRepeatedSubarray {
    static constexpr long long MOD = (1LL << 31) - 1;
    static constexpr long long BASE = 1'000'003;

public:
    int findLength(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int lo = 0, hi = std::ssize(nums1.size() < nums2.size() ? nums1 : nums2);
        while (lo < hi) {
            int length = lo + (hi - lo + 1) / 2;
            if (common(nums1, nums2, length)) lo = length;
            else hi = length - 1;
        }
        return lo;
    }

private:
    bool common(const std::vector<int>& a, const std::vector<int>& b, int length) {
        std::vector<long long> ha = hashes(a, length), hb = hashes(b, length);
        MyHashMap<long long, int> start;
        for (int i = 0; i < std::ssize(ha); ++i) start.putIfAbsent(ha[i], i);
        for (int j = 0; j < std::ssize(hb); ++j) {
            std::optional<int> i = start.get(hb[j]);
            // equal hashes can still be a collision, so compare the values too
            if (i.has_value() && std::equal(a.begin() + *i, a.begin() + *i + length, b.begin() + j)) return true;
        }
        return false;
    }

    std::vector<long long> hashes(const std::vector<int>& a, int length) {
        std::vector<long long> out(a.size() - length + 1);
        long long hash = 0, top = 1;
        for (int i = 1; i < length; ++i) top = top * BASE % MOD;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (i >= length) hash = (hash + MOD - (a[i - length] + 1) * top % MOD) % MOD;
            hash = (hash * BASE + a[i] + 1) % MOD;
            if (i >= length - 1) out[i - length + 1] = hash;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, b) {
  let l = 0, h = Math.min(a.length, b.length); const W = (x, k) => x.slice(0, x.length - k + 1).map((_, i) => x.slice(i, i + k).join('')); A.step('Search the largest common length.', A.arr('nums1', a), A.arr('nums2', b), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h + 1) >> 1, p = W(a, m), q = W(b, m), j = q.findIndex(x => p.includes(x)), i = j < 0 ? -1 : p.indexOf(q[j]); A.step(`Length ${m}: ${j < 0 ? 'no common window. Go shorter.' : `window ${q[j]} is in both. Try longer.`}`, A.arr('windows of nums1 (hashed)', p, { noIdx: true, hl: i < 0 ? {} : { [i]: 'ok' } }), A.arr('windows of nums2', q, { noIdx: true, hl: j < 0 ? Object.fromEntries(q.map((_, k) => [k, 'bad'])) : { [j]: 'ok' } }), A.vars({ low: l, high: h })); if (j < 0) h = m - 1; else l = m; } A.step(`Largest length: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Three in common', '5 and 5 numbers', () => run([1, 2, 3, 2, 1], [3, 2, 1, 4, 7]));
A.scenario('Longer arrays', '9 and 8 numbers', () => run([4, 1, 5, 9, 2, 6, 5, 3, 5], [1, 5, 9, 2, 7, 6, 5, 3]));
""",
        ),
    ],
)
