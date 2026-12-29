"""2551. Put Marbles in Bags"""

PROBLEM = dict(
    num=2551,
    slug='put-marbles-in-bags',
    title='Put Marbles in Bags',
    diff='Hard',
    topic='Greedy',
    spec=r"""
Split `weights` into `k` non-empty contiguous bags. A bag from `i` to `j` costs `weights[i] + weights[j]`; the score is the sum of all costs. Return the difference between the largest and the smallest possible score.

**Example**
```
[1,3,5,1], k = 2 → 4
[1,3], k = 2     → 0
```

**Constraints**
* `1 <= k <= weights.length <= 10^5`
""",
    test=r"""
static PutMarblesInBags solution;

TEST(examples) {
    expectEqual(4LL, solution.putMarbles({1, 3, 5, 1}, 2));
    expectEqual(0LL, solution.putMarbles({1, 3}, 2));
    expectEqual(0LL, solution.putMarbles({5, 6, 7}, 1));
    expectEqual(3LL, solution.putMarbles({1, 4, 2, 5, 2}, 3));
}
""",
    versions=[
        dict(
            name='DP over bags',
            idea='Compute the smallest and largest score for every prefix and number of bags.',
            approach=r"""
**Try the last bag.** The best score for the first `j` marbles in `b` bags is the best over the start `i` of the last bag. Do this once for the minimum and once for the maximum.

* Time: **O(k · n²)** — each bag count, end and start.
* Space: **O(n)** — one row for each bag count, replaced as it grows.
""",
            code=r"""
class PutMarblesInBags {
public:
    long long putMarbles(const std::vector<int>& weights, int k) { return best(weights, k, 1) + best(weights, k, -1); }

private:
    /** The largest score, with every weight multiplied by sign. */
    long long best(const std::vector<int>& w, int k, int sign) {
        int n = std::ssize(w);
        long long none = LLONG_MIN / 2;
        std::vector<long long> prev(n + 1, none);
        prev[0] = 0;
        for (int b = 1; b <= k; ++b) {
            std::vector<long long> next(n + 1, none);
            for (int j = b; j <= n; ++j)
                for (int i = b - 1; i < j; ++i)
                    next[j] = std::max(next[j], prev[i] + static_cast<long long>(sign) * (w[i] + w[j - 1]));
            prev = std::move(next);
        }
        return prev[n];
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(w, k) {
  const n = w.length; const go = (nm, f, z) => { let p = [0, ...w.map(() => z)]; for (let b = 1; b <= k; b++) { const q = new Array(n + 1).fill(z); for (let j = b; j <= n; j++) for (let i = b - 1; i < j; i++) q[j] = f(q[j], p[i] + w[i] + w[j - 1]); p = q; A.step(`${nm} score with ${b} bag${b > 1 ? 's' : ''} for the first j marbles.`, A.arr('weights', w), A.arr(`${nm.toLowerCase()} by prefix length`, p.map(x => (Math.abs(x) === Infinity ? '–' : x)), { hl: { [n]: 'cur' } })); } return p[n]; }; A.step('Try every start for the last bag.', A.arr('weights', w)); const a = go('Smallest', Math.min, Infinity), b = go('Largest', Math.max, -Infinity); A.step(`${b} − ${a} = ${b - a}.`, A.text('Result', b - a, 'ok'));
}
A.scenario('One cut', '[1,3,5,1], k = 2', () => run([1, 3, 5, 1], 2));
""",
        ),
        dict(
            name='Sort the cut costs',
            idea='Each cut between two bags costs the sum of its two neighbours, whatever the other cuts are.',
            approach=r"""
**Independent cuts.** The first and last marble count in every split. A cut between `i` and `i + 1` adds `weights[i] + weights[i + 1]`. Choose `k - 1` cuts: the largest ones for the maximum, the smallest for the minimum.

* Time: **O(n log n)** — sorting the cut costs.
* Space: **O(n)** — the cut costs.
""",
            code=r"""
class PutMarblesInBags {
public:
    long long putMarbles(const std::vector<int>& weights, int k) {
        int cuts = std::ssize(weights) - 1;
        std::vector<int> cost(cuts);
        for (int i = 0; i < cuts; ++i) cost[i] = weights[i] + weights[i + 1];
        std::sort(cost.begin(), cost.end());
        long long difference = 0;
        for (int i = 0; i < k - 1; ++i) difference += cost[cuts - 1 - i] - cost[i];
        return difference;
    }
};
""",
            trace=r"""
function run(w, k) {
  const c = w.slice(1).map((x, i) => w[i] + x); A.step(`${k} bags need ${k - 1} cut${k === 2 ? '' : 's'}.`, A.arr('weights', w)); c.forEach((x, i) => A.step(`A cut between ${w[i]} and ${w[i + 1]} costs ${x}.`, A.arr('weights', w, { hl: { [i]: 'cur', [i + 1]: 'cur' } }), A.arr('cut costs', c.slice(0, i + 1)))); c.sort((a, b) => a - b); const lo = c.slice(0, k - 1).reduce((a, b) => a + b, 0), hi = c.slice(c.length - k + 1).reduce((a, b) => a + b, 0); A.step(`Sorted: the smallest cut${k === 2 ? '' : 's'} cost ${lo}, the largest ${hi}.`, A.arr('sorted cut costs', c, { hl: { ...Object.fromEntries([...Array(k - 1).keys()].map(i => [i, 'ok'])), ...Object.fromEntries([...Array(k - 1).keys()].map(i => [c.length - 1 - i, 'alt'])) } })); A.step(`Difference: ${hi - lo}.`, A.text('Result', hi - lo, 'ok'));
}
A.scenario('One cut', '[1,3,5,1], k = 2', () => run([1, 3, 5, 1], 2));
A.scenario('Two cuts', '[1,4,2,8,2,3], k = 3', () => run([1, 4, 2, 8, 2, 3], 3));
""",
        ),
    ],
)
