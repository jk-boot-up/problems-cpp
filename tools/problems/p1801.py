"""1801. Number of Orders in the Backlog"""

PROBLEM = dict(
    num=1801,
    slug='number-of-orders-in-the-backlog',
    title='Number of Orders in the Backlog',
    diff='Medium',
    topic='Heap',
    spec=r"""
`orders[i] = [price, amount, type]` stands for `amount` orders, type 0 to buy, type 1 to sell. A buy order is matched with the cheapest sell order in the backlog if that costs at most its price; a sell order with the highest buy order that pays at least its price. Unmatched orders join the backlog. Return their number at the end, modulo `10^9 + 7`.

**Example**
```
[[10,5,0],[15,2,1],[25,1,1],[30,4,0]] → 6
```

**Constraints**
* up to `10^5` entries, prices and amounts up to `10^9`
""",
    test=r"""
static OrdersInBacklog solution;

TEST(examples) {
    expectEqual(6, solution.getNumberOfBacklogOrders({{10, 5, 0}, {15, 2, 1}, {25, 1, 1}, {30, 4, 0}}));
    expectEqual(999999984,
                solution.getNumberOfBacklogOrders({{7, 1000000000, 1}, {15, 3, 0}, {5, 999999995, 0}, {5, 1, 1}}));
    expectEqual(0, solution.getNumberOfBacklogOrders({{5, 3, 0}, {5, 3, 1}}));
}
""",
    versions=[
        dict(
            name='Search a list',
            idea='Keep the backlog in a plain list and scan for the best partner each time.',
            approach=r"""
**Direct simulation.** For each trade, look through the whole backlog for the cheapest seller or the best paying buyer that matches.

* Time: **O(n²)** — a scan per trade; each trade finishes a batch.
* Space: **O(n)** — the backlog.
""",
            code=r"""
class OrdersInBacklog {
public:
    int getNumberOfBacklogOrders(const std::vector<std::vector<int>>& orders) {
        std::vector<std::vector<int>> backlog;
        for (std::vector<int> o : orders) {
            int sign = o[2] == 0 ? 1 : -1;  // for sellers, compare the other way round
            while (o[1] > 0) {
                auto best = backlog.end();
                for (auto b = backlog.begin(); b != backlog.end(); ++b) {
                    if ((*b)[2] == o[2] || sign * (o[0] - (*b)[0]) < 0) continue;
                    if (best == backlog.end() || sign * ((*best)[0] - (*b)[0]) > 0) best = b;
                }
                if (best == backlog.end()) break;
                int traded = std::min(o[1], (*best)[1]);
                o[1] -= traded;
                (*best)[1] -= traded;
                if ((*best)[1] == 0) backlog.erase(best);
            }
            if (o[1] > 0) backlog.push_back(o);
        }
        long long total = 0;
        for (const std::vector<int>& o : backlog) total += o[1];
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(O) {
  const L = [], N = ['buy', 'sell']; const V = hl => A.arr('backlog', L.map(x => `${N[x[2]]} ${x[1]} at ${x[0]}`), { noIdx: true, hl }); A.step('Search the whole backlog for the best partner.', V({})); for (const q of O) { const o = q.slice(), s = o[2] ? -1 : 1; A.step(`New: ${N[o[2]]} ${o[1]} at ${o[0]}.`, V({})); while (o[1]) { let b = -1; L.forEach((x, i) => { if (x[2] !== o[2] && s * (o[0] - x[0]) >= 0 && (b < 0 || s * (L[b][0] - x[0]) > 0)) b = i; }); if (b < 0) break; const t = Math.min(o[1], L[b][1]); A.step(`Best partner: ${N[L[b][2]]} at ${L[b][0]}. Trade ${t}.`, V({ [b]: 'ok' })); o[1] -= t; L[b][1] -= t; if (!L[b][1]) L.splice(b, 1); } if (o[1]) { L.push(o); A.step(`${o[1]} without a partner join the backlog.`, V({ [L.length - 1]: 'cur' })); } } const r = L.reduce((a, b) => a + b[1], 0); A.step(`${r} orders are left.`, A.text('Result', r, 'ok'));
}
A.scenario('A late buyer', '4 batches', () => run([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]));
""",
        ),
        dict(
            name='Two heaps',
            idea='Buy orders meet the cheapest sell order, sell orders the most expensive buy order.',
            approach=r"""
**Whole batches.** A min-heap holds the sell batches, a max-heap the buy batches. A new batch trades with the top of the other heap as long as prices match; the smaller amount disappears each time. What is left goes into its own heap.

* Time: **O(n log n)** — each trade finishes at least one batch.
* Space: **O(n)** — the heaps.
""",
            code=r"""
class OrdersInBacklog {
    struct Order {
        int price;
        int amount;
    };

    struct LowestOnTop {
        bool operator()(const Order& a, const Order& b) const { return a.price > b.price; }
    };

    struct HighestOnTop {
        bool operator()(const Order& a, const Order& b) const { return a.price < b.price; }
    };

public:
    int getNumberOfBacklogOrders(const std::vector<std::vector<int>>& orders) {
        std::priority_queue<Order, std::vector<Order>, HighestOnTop> buy;
        std::priority_queue<Order, std::vector<Order>, LowestOnTop> sell;
        for (const std::vector<int>& o : orders) {
            const int price = o[0];
            if (o[2] == 0) {
                int left = trade(sell, o[1], [&](int offered) { return offered <= price; });
                if (left > 0) buy.push({price, left});
            } else {
                int left = trade(buy, o[1], [&](int offered) { return offered >= price; });
                if (left > 0) sell.push({price, left});
            }
        }
        return static_cast<int>((drain(buy) + drain(sell)) % 1'000'000'007);
    }

private:
    /** Trades with the best orders of the other side; returns the amount that is left. */
    template <typename Heap, typename Accepts>
    int trade(Heap& other, int left, Accepts accepts) {
        while (left > 0 && !other.empty() && accepts(other.top().price)) {
            Order best = other.top();
            other.pop();
            int traded = std::min(left, best.amount);
            left -= traded;
            best.amount -= traded;
            if (best.amount > 0) other.push(best);
        }
        return left;
    }

    template <typename Heap>
    long long drain(Heap& heap) {
        long long total = 0;
        for (; !heap.empty(); heap.pop()) total += heap.top().amount;
        return total;
    }
};
""",
            trace=r"""
function run(O) {
  const B = [], S = []; const V = () => [A.arr('buy backlog, highest first', B.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } }), A.arr('sell backlog, cheapest first', S.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } })]; A.step('Both backlogs are empty.', V()); for (const [p, n, t] of O) { let l = n; const o = t ? B : S; const m = []; while (l && o.length && (t ? o[0][0] >= p : o[0][0] <= p)) { const k = Math.min(l, o[0][1]); m.push(`${k} at ${o[0][0]}`); l -= k; o[0][1] -= k; if (!o[0][1]) o.shift(); } if (l) { const q = t ? S : B; q.push([p, l]); q.sort((a, b) => (t ? a[0] - b[0] : b[0] - a[0])); } A.step(`${t ? 'Sell' : 'Buy'} ${n} at ${p}: ${m.length ? `trade ${m.join(', ')}` : 'no match'}${l ? `; ${l} join the backlog` : '; all done'}.`, V()); } const r = [...B, ...S].reduce((a, b) => a + b[1], 0); A.step(`${r} orders are left.`, A.text('Result', r, 'ok'));
}
A.scenario('A late buyer', '4 batches', () => run([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]));
A.scenario('Sellers meet buyers', '4 batches', () => run([[8, 3, 0], [9, 2, 0], [7, 4, 1], [10, 2, 1]]));
""",
        ),
    ],
)
