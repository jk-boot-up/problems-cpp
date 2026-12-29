"""638. Shopping Offers"""

PROBLEM = dict(
    num=638,
    slug='shopping-offers',
    title='Shopping Offers',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
`price[i]` is the price of one piece of item `i`. An offer contains numbers of pieces and, as its last entry, a price; it can be used any number of times. Buy exactly `needs` and return the lowest price.

**Example**
```
price = [2,5], special = [[3,0,5],[1,2,10]], needs = [3,2]               → 14
price = [2,3,4], special = [[1,1,0,4],[2,2,1,9]], needs = [1,2,1]        → 11
```

**Constraints**
* up to `6` items with needs up to `10`, up to `100` offers
""",
    test=r"""
static ShoppingOffers solution;

TEST(examples) {
    expectEqual(14, solution.shoppingOffers({2, 5}, {{3, 0, 5}, {1, 2, 10}}, {3, 2}));
    expectEqual(11, solution.shoppingOffers({2, 3, 4}, {{1, 1, 0, 4}, {2, 2, 1, 9}}, {1, 2, 1}));
    expectEqual(6, solution.shoppingOffers({3}, {{2, 9}}, {2}));
}
""",
    versions=[
        dict(
            name='Offers one after another',
            idea='Decide for each offer how often it is used.',
            approach=r"""
**Backtracking without memory.** Go through the offers in a fixed order: use the current one again or go on to the next. Every combination is tried only once, but equal needs are still computed repeatedly.

* Time: **O(k)** — `k` is the number of possible combinations of offers, which can grow exponentially.
* Space: **O(n · d)** — recursion depth `d` with the needs of `n` items.
""",
            code=r"""
class ShoppingOffers {
public:
    int shoppingOffers(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                       const std::vector<int>& needs) {
        return buy(price, special, needs, 0);
    }

private:
    int buy(const std::vector<int>& price, const std::vector<std::vector<int>>& special, const std::vector<int>& needs,
            int from) {
        int best = 0, n = std::ssize(needs);
        for (int i = 0; i < n; ++i) best += needs[i] * price[i];
        for (int k = from; k < std::ssize(special); ++k) {
            const std::vector<int>& offer = special[k];
            std::vector<int> rest;
            for (int i = 0; i < n; ++i) rest.push_back(needs[i] - offer[i]);
            if ((*std::min_element(rest.begin(), rest.end())) >= 0)
                best = std::min(best, offer[n] + buy(price, special, rest, k));
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(P, S, N) {
  let b = Infinity; const U = [], T = S.map(o => `(${o.slice(0, -1)}) for ${o.at(-1)}`); A.step('Try every combination of offers.', A.arr('price', P), A.arr('offers', T), A.arr('needs', N)); (function f(n, c, s) { const d = n.reduce((t, x, i) => t + x * P[i], 0), w = c + d < b; b = Math.min(b, c + d); A.step(`${U.length ? `Offers ${U.join(', ')} cost ${c}` : 'No offer'}, the rest (${n.join(', ')}) costs ${d}: ${c + d}${w ? ', best so far' : ''}.`, A.arr('offers', T, { hl: Object.fromEntries(U.map(u => [u, 'ok'])) }), A.vars({ best: b })); for (let k = s; k < S.length; k++) { const r = n.map((x, i) => x - S[k][i]); if (r.some(x => x < 0)) continue; U.push(k); f(r, c + S[k].at(-1), k); U.pop(); } })(N, 0, 0); A.step(`Lowest price: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Offers in any order', 'needs (4, 4)', () => run([4, 5], [[1, 2, 9], [2, 1, 8]], [4, 4]));
""",
        ),
        dict(
            name='Memoize the remaining needs',
            idea='The cheapest way to buy the rest depends only on what is still needed.',
            approach=r"""
**Top-down DP.** For given needs, the answer is the price without offers or, for each offer that fits, its price plus the answer for the remaining needs. Different orders of the same offers lead to the same needs, so store the results in a map with the list as key.

* Time: **O(11^n · s · n)** — `n` items, `s` offers: at most 11^n different needs.
* Space: **O(11^n)** — the stored results.
""",
            code=r"""
class ShoppingOffers {
    MyHashMap<std::vector<int>, int> memo;

public:
    int shoppingOffers(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                       const std::vector<int>& needs) {
        memo = {};
        return cheapest(price, special, needs);
    }

private:
    int cheapest(const std::vector<int>& price, const std::vector<std::vector<int>>& special,
                 const std::vector<int>& needs) {
        std::optional<int> known = memo.get(needs);
        if (known.has_value()) return *known;
        int best = 0, n = std::ssize(needs);
        for (int i = 0; i < n; ++i) best += needs[i] * price[i];
        for (const std::vector<int>& offer : special) {
            std::vector<int> rest;
            for (int i = 0; i < n && needs[i] >= offer[i]; ++i) rest.push_back(needs[i] - offer[i]);
            if (std::ssize(rest) == n) best = std::min(best, offer[n] + cheapest(price, special, rest));
        }
        memo[needs] = best;
        return best;
    }
};
""",
            trace=r"""
function run(P, S, N) {
  const M = {}, T = S.map(o => `(${o.slice(0, -1)}) for ${o.at(-1)}`); A.step('Compare single prices with the offers.', A.arr('price', P), A.arr('offers', T), A.arr('needs', N)); const f = n => { const k = n.join(', '); if (M[k] !== undefined) return M[k]; const d = n.reduce((s, x, i) => s + x * P[i], 0); let b = d, u = -1; S.forEach((o, j) => { const r = n.map((x, i) => x - o[i]); if (r.every(x => x >= 0)) { const v = o.at(-1) + f(r); if (v < b) { b = v; u = j; } } }); M[k] = b; A.step(`Needs (${k}): ${d} with single prices, ${u < 0 ? 'no offer is cheaper' : `${b} with the offer ${T[u]}`}.`, A.arr('offers', T, { hl: u < 0 ? {} : { [u]: 'ok' } }), A.map('best price by needs', M, { hl: k })); return b; }; const r = f(N); A.step(`Lowest price: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Two items', 'needs (3, 2)', () => run([2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]));
A.scenario('Offers in any order', 'needs (4, 4)', () => run([4, 5], [[1, 2, 9], [2, 1, 8]], [4, 4]));
""",
        ),
    ],
)
