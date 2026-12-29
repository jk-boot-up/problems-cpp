"""2226. Maximum Candies Allocated to K Children"""

PROBLEM = dict(
    num=2226,
    slug='maximum-candies-allocated-to-k-children',
    title='Maximum Candies Allocated to K Children',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Piles of candies may be divided but not merged. Give each of `k` children the same number of candies, each from a single pile. Return the largest possible number per child.

**Example**
```
[5,8,6], k = 3 → 5
[2,5], k = 11  → 0
```

**Constraints**
* `1 <= candies.length <= 10^5`, `1 <= k <= 10^12`
""",
    test=r"""
static MaximumCandies solution;

TEST(examples) {
    expectEqual(5, solution.maximumCandies({5, 8, 6}, 3));
    expectEqual(0, solution.maximumCandies({2, 5}, 11));
    expectEqual(4, solution.maximumCandies({9, 9}, 4));
    expectEqual(1, solution.maximumCandies({3, 4}, 7));
}
""",
    versions=[
        dict(
            name='Try every share',
            idea='Lower the share by one until enough children can be fed.',
            approach=r"""
**Linear search.** Start with the largest pile and go down. The first share that is enough is the answer.

* Time: **O(n · V)** — `V` is the largest pile.
* Space: **O(1)**
""",
            code=r"""
class MaximumCandies {
public:
    int maximumCandies(const std::vector<int>& candies, long long k) {
        int share = 0;
        for (int c : candies) share = std::max(share, c);
        for (; share > 0; --share) {
            long long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) break;
        }
        return share;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  A.step(`Start with the largest pile and go down.`, A.arr('candies', a)); for (let m = Math.max(...a); m >= 0; m--) { if (!m) { A.step('Not even one candy each is possible.', A.text('Result', 0, 'bad')); return; } const c = a.map(x => Math.floor(x / m)), s = c.reduce((x, y) => x + y); A.step(`Share ${m}: ${s} child${s === 1 ? '' : 'ren'}${s >= k ? ', enough' : ''}.`, A.arr('candies', a), A.arr('children per pile', c)); if (s >= k) { A.step(`${m} per child.`, A.text('Result', m, 'ok')); return; } }
}
A.scenario('Three children', '[5,8,6]', () => run([5, 8, 6], 3));
""",
        ),
        dict(
            name='Search the share',
            idea='A share of s feeds the sum of pile / s children; find the largest share that feeds k.',
            approach=r"""
**Binary search on the answer.** The larger the share, the fewer children can be fed. Search between 0 (always possible) and the largest pile. The number of children needs `long long`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**
""",
            code=r"""
class MaximumCandies {
public:
    int maximumCandies(const std::vector<int>& candies, long long k) {
        int lo = 0, hi = 0;
        for (int c : candies) hi = std::max(hi, c);
        while (lo < hi) {
            int share = lo + (hi - lo + 1) / 2;
            long long children = 0;
            for (int c : candies) children += c / share;
            if (children >= k) lo = share;
            else hi = share - 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a, k) {
  let l = 0, h = Math.max(...a); A.step(`Search the largest share for ${k} children.`, A.arr('candies', a), A.vars({ low: l, high: h })); while (l < h) { const m = (l + h + 1) >> 1, c = a.map(x => Math.floor(x / m)), s = c.reduce((x, y) => x + y), ok = s >= k; A.step(`Share ${m}: enough for ${s} child${s === 1 ? '' : 'ren'}. ${ok ? 'Try more.' : 'Too few, try less.'}`, A.arr('candies', a), A.arr('children per pile', c, { hl: Object.fromEntries(c.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h })); if (ok) l = m; else h = m - 1; } A.step(`${l} per child.`, A.text('Result', l, 'ok'));
}
A.scenario('Three children', '[5,8,6]', () => run([5, 8, 6], 3));
A.scenario('Too many children', '[2,5], k = 11', () => run([2, 5], 11));
""",
        ),
    ],
)
