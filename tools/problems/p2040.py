"""2040. Kth Smallest Product of Two Sorted Arrays"""

PROBLEM = dict(
    num=2040,
    slug='kth-smallest-product-of-two-sorted-arrays',
    title='Kth Smallest Product of Two Sorted Arrays',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
Both arrays are sorted and may contain negative numbers. Return the `k`-th smallest of all products `nums1[i] * nums2[j]` (`k` starts at 1).

**Example**
```
[2,5], [3,4], k = 2                → 8
[-4,-2,0,3], [2,4], k = 6          → 0
[-2,-1,0,1,2], [-3,-1,2,4,5], k = 3 → -6
```

**Constraints**
* up to `5 * 10^4` numbers each, values from `-10^5` to `10^5`
""",
    test=r"""
static KthProduct solution;

TEST(examples) {
    expectEqual(8LL, solution.kthSmallestProduct({2, 5}, {3, 4}, 2));
    expectEqual(0LL, solution.kthSmallestProduct({-4, -2, 0, 3}, {2, 4}, 6));
    expectEqual(-6LL, solution.kthSmallestProduct({-2, -1, 0, 1, 2}, {-3, -1, 2, 4, 5}, 3));
    expectEqual(10000000000LL, solution.kthSmallestProduct({-100000, 100000}, {-100000, 100000}, 4));
}
""",
    versions=[
        dict(
            name='Sort all products',
            idea='Compute every product and sort.',
            approach=r"""
**Brute force.** Simple and correct, but with two large arrays there are billions of products.

* Time: **O(n · m · log(n · m))** — sorting all products.
* Space: **O(n · m)** — all products.
""",
            code=r"""
class KthProduct {
public:
    long long kthSmallestProduct(const std::vector<int>& nums1, const std::vector<int>& nums2, long long k) {
        std::vector<long long> products(nums1.size() * nums2.size());
        int i = 0;
        for (long long a : nums1)
            for (int b : nums2) products[i++] = a * b;
        std::sort(products.begin(), products.end());
        return products[static_cast<int>(k) - 1];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(a, b, k) {
  const P = []; A.step('Compute all products.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { b.forEach(y => P.push(x * y + 0)); A.step(`Products with ${x}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('products', P, { hl: Object.fromEntries(b.map((_, j) => [P.length - 1 - j, 'cur'])) })); }); P.sort((x, y) => x - y); A.step('Sort them.', A.arr('products', P)); A.step(`Number ${k} from the left is ${P[k - 1]}.`, A.arr('products', P, { hl: { [k - 1]: 'ok' } }), A.text('Result', P[k - 1], 'ok'));
}
A.scenario('With a zero', 'k = 6', () => run([-4, -2, 0, 3], [2, 4], 6));
""",
        ),
        dict(
            name='Search the value',
            idea='Count how many products are at most v; the smallest v with at least k of them is the answer.',
            approach=r"""
**Two nested searches.** The count of products `<= v` never falls when `v` rises, so bisect over `v`. For a fixed number `a`, the products with the sorted `nums2` are sorted too: rising for `a >= 0`, falling for `a < 0`. So a second binary search finds how many of them are at most `v`.

* Time: **O(n · log m · log R)** — `R` is the range of the products, about `2 · 10^10`.
* Space: **O(1)**
""",
            code=r"""
class KthProduct {
public:
    long long kthSmallestProduct(const std::vector<int>& nums1, const std::vector<int>& nums2, long long k) {
        long long lo = -10'000'000'000LL, hi = 10'000'000'000LL;
        while (lo < hi) {
            long long v = std::midpoint(lo, hi);
            if (count(nums1, nums2, v) >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }

private:
    long long count(const std::vector<int>& nums1, const std::vector<int>& nums2, long long v) {
        long long total = 0;
        for (long long a : nums1) {
            int lo = 0, hi = std::ssize(nums2);  // first index where "product <= v" changes
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if ((a * nums2[mid] <= v) == (a >= 0)) lo = mid + 1;
                else hi = mid;
            }
            total += a >= 0 ? lo : static_cast<int>(nums2.size()) - lo;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a, b, k) {
  const G = a.map(x => b.map(y => x * y + 0)), F = G.flat(); let l = Math.min(...F), h = Math.max(...F); A.step('All products, only shown here for orientation. Rows: nums1, columns: nums2.', A.arr('nums1', a), A.arr('nums2', b), A.grid('products', G)); A.step(`The answer is between ${l} and ${h}.`, A.vars({ lo: l, hi: h, k })); while (l < h) { const v = l + Math.floor((h - l) / 2), H = {}; let c = 0; G.forEach((r, i) => r.forEach((x, j) => { if (x <= v) { c++; H[`${i},${j}`] = 'ok'; } })); const o = c >= k; A.step(`${c} product${c === 1 ? ' is' : 's are'} at most ${v}: ${o ? `enough, the answer is ${v} or lower` : `too few, the answer is higher`}.`, A.grid('products', G, { hl: H }), A.vars({ v, lo: o ? l : v + 1, hi: o ? v : h, k })); if (o) h = v; else l = v + 1; } A.step(`Product number ${k} is ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Positive numbers', 'k = 2', () => run([2, 5], [3, 4], 2));
A.scenario('Negative numbers', 'k = 3', () => run([-2, -1, 0, 1, 2], [-3, -1, 2, 4, 5], 3));
""",
        ),
    ],
)
