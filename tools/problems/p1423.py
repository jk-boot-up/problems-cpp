"""1423. Maximum Points You Can Obtain from Cards"""

PROBLEM = dict(
    num=1423,
    slug='maximum-points-you-can-obtain-from-cards',
    title='Maximum Points You Can Obtain from Cards',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Cards lie in a row. In each of exactly `k` steps you take one card from either end. Return the maximum total of `cardPoints` you can collect.

**Example**
```
[1,2,3,4,5,6,1],  k = 3 → 12
[2,2,2],          k = 2 → 4
[9,7,7,9,7,7,9],  k = 7 → 55
```

**Constraints**
* `1 <= k <= cardPoints.length <= 10^5`
""",
    test=r"""
static MaxPointsFromCards solution;

TEST(examples) {
    expectEqual(12, solution.maxScore({1, 2, 3, 4, 5, 6, 1}, 3));
    expectEqual(4, solution.maxScore({2, 2, 2}, 2));
    expectEqual(55, solution.maxScore({9, 7, 7, 9, 7, 7, 9}, 7));
    expectEqual(202, solution.maxScore({1, 79, 80, 1, 1, 1, 200, 1}, 3));
}
""",
    versions=[
        dict(
            name='Recursion on both ends',
            idea='Try the left card and the right card at every step.',
            approach=r"""
**Try everything.** `take(l, r, k)` is the better of taking card `l` or card `r` and solving the rest.

* Time: **O(2^k)** — two choices per step.
* Space: **O(k)** — recursion depth.
""",
            code=r"""
class MaxPointsFromCards {
public:
    int maxScore(const std::vector<int>& cardPoints, int k) {
        return take(cardPoints, 0, static_cast<int>(cardPoints.size()) - 1, k);
    }

private:
    int take(const std::vector<int>& c, int l, int r, int k) {
        if (k == 0) return 0;
        return std::max(c[l] + take(c, l + 1, r, k - 1), c[r] + take(c, l, r - 1, k - 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, k) {
  let best = 0; A.step(`Each of the ${k} steps has two choices, so there are ${2 ** k} orders.`, A.arr('cards', a));
  (function f(l, r, left, s, w) { if (!left) { best = Math.max(best, s); A.step(`${w}: ${s} points.`, A.arr('cards', a, { hl: Object.fromEntries(a.map((_, i) => [i, i < l || i > r ? 'ok' : ''])) }), A.vars({ best })); return; } f(l + 1, r, left - 1, s + a[l], w + 'L'); f(l, r - 1, left - 1, s + a[r], w + 'R'); })(0, a.length - 1, k, 0, '');
  A.step(`Best score: ${best}. Many orders reached the same cards.`, A.text('Result', best, 'ok'));
}
A.scenario('Right side wins', '[1,2,3,4,5,6,1], k = 3', () => run([1, 2, 3, 4, 5, 6, 1], 3));
""",
        ),
        dict(
            name='Window over the cards you leave',
            idea='Taking k cards from the ends leaves one contiguous block of n − k cards; make that block as cheap as possible.',
            approach=r"""
**Trade one end for the other.** Start with the first `k` cards. Then give back the last of them and take a card from the right end instead, one at a time. These are all
`k + 1` possible splits; keep the best sum.

* Time: **O(k)** — one swap per split.
* Space: **O(1)**
""",
            code=r"""
class MaxPointsFromCards {
public:
    int maxScore(const std::vector<int>& cardPoints, int k) {
        int sum = 0;
        for (int i = 0; i < k; ++i) sum += cardPoints[i];
        int best = sum;
        for (int back = 1; back <= k; ++back) {
            sum += cardPoints[std::ssize(cardPoints) - back] - cardPoints[k - back];
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length; let s = a.slice(0, k).reduce((x, y) => x + y), best = s; const hl = f => Object.fromEntries(a.map((_, i) => [i, i < f || i >= n - (k - f) ? 'ok' : '']));
  A.step(`Take the first ${k} cards: ${s} points.`, A.arr('cards', a, { hl: hl(k) }), A.vars({ sum: s, best }));
  for (let b = 1; b <= k; b++) { s += a[n - b] - a[k - b]; best = Math.max(best, s); A.step(`Give back ${a[k - b]} on the left, take ${a[n - b]} on the right: ${s}.`, A.arr('cards', a, { hl: { ...hl(k - b), [n - b]: 'cur' } }), A.vars({ sum: s, best })); }
  A.step(`Best score: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Right side wins', '[1,2,3,4,5,6,1], k = 3', () => run([1, 2, 3, 4, 5, 6, 1], 3));
A.scenario('A big card near the end', '[1,79,80,1,1,1,200,1], k = 3', () => run([1, 79, 80, 1, 1, 1, 200, 1], 3));
""",
        ),
    ],
)
