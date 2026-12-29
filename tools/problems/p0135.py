"""135. Candy"""

PROBLEM = dict(
    num=135,
    slug='candy',
    title='Candy',
    diff='Hard',
    topic='Array / String',
    spec=r"""
`n` children stand in a line; `ratings[i]` is child `i`'s rating. Give out candies so that:
* every child gets at least one candy, and
* a child with a higher rating than a neighbour gets more candies than that neighbour.

Return the minimum total number of candies.

**Example 1**
```
Input:  ratings = [1,0,2]
Output: 5   (2, 1, 2)
```

**Example 2**
```
Input:  ratings = [1,2,2]
Output: 4   (1, 2, 1)
```

**Constraints**
* `1 <= n <= 2 * 10^4`
* `0 <= ratings[i] <= 2 * 10^4`
""",
    test=r"""
static Candy solution;

TEST(valley) { expectEqual(5, solution.candy({1, 0, 2})); }

TEST(equalNeighbours) { expectEqual(4, solution.candy({1, 2, 2})); }

TEST(decreasing) { expectEqual(6, solution.candy({3, 2, 1})); }

TEST(single) { expectEqual(1, solution.candy({7})); }
""",
    versions=[
        dict(
            name='Correct until nothing changes',
            idea='Give everyone one candy and raise each child that has too few.',
            approach=r"""
**Repeat the rules.** Go through the row; a child with a higher rating than a neighbour needs at least one candy more than this neighbour. Raise only as far as needed. A pass without a change ends the search. Long falling rows need many passes.

* Time: **O(n²)** — up to `n` passes.
* Space: **O(n)** — the candies.
""",
            code=r"""
class Candy {
public:
    int candy(const std::vector<int>& ratings) {
        int n = std::ssize(ratings);
        std::vector<int> candies(n, 1);
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < n; ++i) {
                int need = 1;
                if (i > 0 && ratings[i] > ratings[i - 1]) need = candies[i - 1] + 1;
                if (i + 1 < n && ratings[i] > ratings[i + 1]) need = std::max(need, candies[i + 1] + 1);
                if (candies[i] < need) {
                    candies[i] = need;
                    changed = true;
                }
            }
        }
        return std::accumulate(candies.begin(), candies.end(), 0);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(R) {
  const n = R.length, C = R.map(() => 1); A.step('One candy for everyone.', A.arr('ratings', R), A.arr('candies', C)); for (let p = 1; ; p++) { let ch = false; for (let i = 0; i < n; i++) { let q = 1; if (i && R[i] > R[i - 1]) q = C[i - 1] + 1; if (i + 1 < n && R[i] > R[i + 1]) q = Math.max(q, C[i + 1] + 1); if (C[i] < q) { C[i] = q; ch = true; A.step(`Pass ${p}: child ${i} needs ${q}.`, A.arr('ratings', R, { hl: { [i]: 'cur' } }), A.arr('candies', C, { hl: { [i]: 'ok' } })); } } if (!ch) { A.step(`Pass ${p}: nothing changes.`, A.arr('ratings', R), A.arr('candies', C)); break; } } const s = C.reduce((a, b) => a + b); A.step(`${s} candies.`, A.text('Result', s, 'ok'));
}
A.scenario('Mountain', '[1,3,4,5,2]', () => run([1, 3, 4, 5, 2]));
A.scenario('Falling row', '[5,4,3,1]', () => run([5, 4, 3, 1]));
""",
        ),
        dict(
            name='Two passes',
            idea='Satisfy left neighbours in one pass and right neighbours in a second pass, taking the max at each child.',
            approach=r"""
**Two passes.** Start everyone at 1. Left to right: if `ratings[i] > ratings[i-1]`, set `candy[i] = candy[i-1] + 1`.
Right to left: if `ratings[i] > ratings[i+1]`, set `candy[i] = max(candy[i], candy[i+1] + 1)`. Both rules now hold with the
fewest candies.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the candy array.
""",
            code=r"""
class Candy {
public:
    int candy(const std::vector<int>& ratings) {
        int n = std::ssize(ratings);
        std::vector<int> candies(n, 1);
        for (int i = 1; i < n; ++i) {
            if (ratings[i] > ratings[i - 1]) {
                candies[i] = candies[i - 1] + 1;
            }
        }
        for (int i = n - 2; i >= 0; --i) {
            if (ratings[i] > ratings[i + 1]) {
                candies[i] = std::max(candies[i], candies[i + 1] + 1);
            }
        }
        return std::accumulate(candies.begin(), candies.end(), 0);
    }
};
""",
            trace=r"""
function run(r) {
  const n = r.length, c = new Array(n).fill(1);
  A.step('Every child starts with one candy.', A.arr('ratings', r), A.arr('candies', c));
  for (let i = 1; i < n; i++) {
    if (r[i] > r[i - 1]) { c[i] = c[i - 1] + 1; A.step(`Left pass: rating ${r[i]} beats its left neighbour's ${r[i - 1]}, so child ${i} gets ${c[i]}, one more than the left neighbour.`, A.arr('ratings', r, { hl: { [i - 1]: 'sel', [i]: 'cur' } }), A.arr('candies', c, { hl: { [i]: 'ok' } })); }
    else A.step(`Left pass: rating ${r[i]} is not higher than ${r[i - 1]}, so no change.`, A.arr('ratings', r, { hl: { [i - 1]: 'sel', [i]: 'dim' } }), A.arr('candies', c));
  }
  for (let i = n - 2; i >= 0; i--) {
    if (r[i] > r[i + 1]) { const old = c[i]; c[i] = Math.max(c[i], c[i + 1] + 1); A.step(`Right pass: rating ${r[i]} beats its right neighbour's ${r[i + 1]}, so child ${i} needs at least ${c[i + 1] + 1}. ${old === c[i] ? 'It already has enough.' : `Raise it to ${c[i]}.`}`, A.arr('ratings', r, { hl: { [i + 1]: 'sel', [i]: 'cur' } }), A.arr('candies', c, { hl: { [i]: 'ok' } })); }
    else A.step(`Right pass: rating ${r[i]} is not higher than ${r[i + 1]}, so no change.`, A.arr('ratings', r, { hl: { [i + 1]: 'sel', [i]: 'dim' } }), A.arr('candies', c));
  }
  const sum = c.reduce((x, y) => x + y, 0);
  A.step(`Both rules hold. Total candies: ${sum}.`, A.arr('ratings', r), A.arr('candies', c, { hl: c.map((_, t) => [t, 'ok']) }), A.text('Result', sum, 'ok'));
}
A.scenario('Mountain', 'ratings = [1,3,4,5,2]', () => run([1, 3, 4, 5, 2]));
A.scenario('Valley', 'ratings = [1,0,2]', () => run([1, 0, 2]));
A.scenario('Edge: equal ratings', 'ratings = [1,2,2]', () => run([1, 2, 2]));
""",
        ),
    ],
)
