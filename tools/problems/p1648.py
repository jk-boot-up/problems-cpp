"""1648. Sell Diminishing-Valued Colored Balls"""

PROBLEM = dict(
    num=1648,
    slug='sell-diminishing-valued-colored-balls',
    title='Sell Diminishing-Valued Colored Balls',
    diff='Medium',
    topic='Greedy',
    spec=r"""
A ball of a colour is worth the number of balls of that colour still in stock. Return the largest total for selling `orders` balls, modulo `10^9 + 7`.

**Example**
```
inventory = [2,5], orders = 4 → 14   (5 + 4 + 3 + 2)
inventory = [3,5], orders = 6 → 19   (5 + 4 + 3 + 3 + 2 + 2)
```

**Constraints**
* `1 <= inventory.length <= 10^5`, `orders <= min(sum, 10^9)`
""",
    test=r"""
static SellColoredBalls solution;

TEST(examples) {
    expectEqual(14, solution.maxProfit({2, 5}, 4));
    expectEqual(19, solution.maxProfit({3, 5}, 6));
    expectEqual(110, solution.maxProfit({2, 8, 4, 10, 6}, 20));
    expectEqual(21, solution.maxProfit({1000000000}, 1000000000));
    expectEqual(373219333, solution.maxProfit({497978859, 167261111, 483575207, 591815159}, 836556809));
}
""",
    versions=[
        dict(
            name='Sell one ball at a time',
            idea='Take the largest pile from a max-heap for every order.',
            approach=r"""
**Heap simulation.** Correct, but the number of orders can be a billion.

* Time: **O(k log n)** — `k` orders.
* Space: **O(n)** — the heap.
""",
            code=r"""
class SellColoredBalls {
public:
    int maxProfit(const std::vector<int>& inventory, int orders) {
        std::priority_queue<int> piles(inventory.begin(), inventory.end());
        long long total = 0;
        for (; orders > 0; --orders) {
            int x = piles.top();
            piles.pop();
            total += x;
            if (x > 1) piles.push(x - 1);
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, k) {
  const p = a.slice(); let t = 0; A.step('Sell from the largest pile each time.', A.arr('piles', p)); for (let i = 1; i <= k; i++) { const m = p.indexOf(Math.max(...p)); t += p[m]; const v = p[m]--; A.step(`Order ${i}: price ${v}.`, A.arr('piles', p, { hl: { [m]: 'ok' } }), A.vars({ total: t })); } A.step(`Largest total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two piles', '[3,5], 6 orders', () => run([3, 5], 6));
""",
        ),
        dict(
            name='Binary search on the last price',
            idea='Find the lowest price that has to be accepted, then sell everything above it.',
            approach=r"""
**Threshold.** Selling all balls with a price of at least `p` takes the sum of `max(0, pile - p + 1)`. Search the smallest `p` for which this does not exceed `orders`, add these series, and sell the remaining orders at price `p - 1`.

* Time: **O(n log V)** — `V` is the largest pile.
* Space: **O(1)**
""",
            code=r"""
class SellColoredBalls {
public:
    int maxProfit(const std::vector<int>& inventory, int orders) {
        long long lo = 1, hi = 1;
        for (int x : inventory) hi = std::max(hi, x + 1LL);
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi), count = 0;
            for (int x : inventory) count += std::max<long long>(0, x - mid + 1);
            if (count <= orders) hi = mid;
            else lo = mid + 1;
        }
        long long mod = 1'000'000'007, total = 0, left = orders;
        for (int x : inventory) {
            if (x < lo) continue;
            left -= x - lo + 1;
            total = (total + (x + lo) * (x - lo + 1) / 2) % mod;
        }
        return static_cast<int>((total + left * (lo - 1)) % mod);
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a, k) {
  let lo = 1, hi = Math.max(...a) + 1; A.step(`Search the lowest price p for which at most ${k} balls cost p or more.`, A.arr('piles', a)); while (lo < hi) { const m = (lo + hi) >> 1, c = a.map(x => Math.max(0, x - m + 1)), n = c.reduce((x, y) => x + y); A.step(`Price ${m} or more: ${n} balls. ${n <= k ? 'Not too many: try lower.' : 'Too many: go higher.'}`, A.arr('piles', a), A.arr('balls sold per pile', c), A.vars({ low: lo, high: hi })); if (n <= k) hi = m; else lo = m + 1; } let t = 0, l = k; a.forEach(x => { for (let v = x; v >= lo; v--) { t += v; l--; } }); A.step(`All balls at ${lo} or more bring ${t}.`, A.vars({ price: lo, total: t, 'orders left': l })); t += l * (lo - 1); A.step(l ? `${l} more at price ${lo - 1}: total ${t}.` : `No orders are left: total ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Five piles', '[2,8,4,10,6], 20 orders', () => run([2, 8, 4, 10, 6], 20));
""",
        ),
        dict(
            name='Lower the highest level',
            idea='Always sell from the largest piles; in sorted order whole levels can be sold at once.',
            approach=r"""
**Sell in layers.** Sort the piles. The `w` largest piles are all at the same height `high` and can go down to the next pile's height `low`. That sells `w · (high - low)` balls at prices from `high` to `low + 1`: an arithmetic series. If fewer orders are left, sell full levels as far as possible and the rest at the next price.

* Time: **O(n log n)** — sorting; then one step per pile.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class SellColoredBalls {
public:
    int maxProfit(std::vector<int> inventory, int orders) {
        std::sort(inventory.begin(), inventory.end());
        long long mod = 1'000'000'007, total = 0, left = orders;
        int n = std::ssize(inventory);
        for (int i = n - 1; left > 0; --i) {
            long long width = n - i, high = inventory[i], low = i > 0 ? inventory[i - 1] : 0;
            long long levels = std::min(high - low, left / width);
            long long bottom = high - levels;
            total = (total + (high + bottom + 1) * levels / 2 % mod * width) % mod;
            left -= levels * width;
            if (bottom > low) {
                // not enough orders for another full level
                total = (total + bottom * left) % mod;
                left = 0;
            }
        }
        return static_cast<int>(total);
    }
};
""",
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let t = 0, l = k; const n = a.length; A.step('Sort the piles. The highest pile has the best price.', A.arr('piles', a), A.vars({ orders: l, total: 0 })); const p = a.slice(); for (let i = n - 1; l > 0; i--) { const w = n - i, h = p[i], lo = i ? p[i - 1] : 0, v = Math.min(h - lo, Math.floor(l / w)), b = h - v; if (v) { let s = 0; for (let x = h; x > b; x--) s += x; t += s * w; l -= v * w; for (let q = i; q < n; q++) p[q] = b; A.step(`${w} pile${w > 1 ? 's' : ''} from height ${h} to ${b}: ${v * w} balls for ${s * w}.`, A.arr('piles', p, { hl: Object.fromEntries([...Array(w).keys()].map(q => [n - 1 - q, 'ok'])) }), A.vars({ orders: l, total: t })); } if (b > lo && l) { t += b * l; for (let q = 0; q < l; q++) p[n - 1 - q]--; A.step(`Only ${l} order${l > 1 ? 's' : ''} left: sell at price ${b}, adding ${b * l}.`, A.arr('piles', p, { hl: Object.fromEntries([...Array(l).keys()].map(q => [n - 1 - q, 'cur'])) }), A.vars({ orders: 0, total: t })); l = 0; } } A.step(`Largest total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two piles', '[2,5], 4 orders', () => run([2, 5], 4));
A.scenario('Five piles', '[2,8,4,10,6], 20 orders', () => run([2, 8, 4, 10, 6], 20));
""",
        ),
    ],
)
