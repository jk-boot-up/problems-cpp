"""2034. Stock Price Fluctuation"""

PROBLEM = dict(
    num=2034,
    slug='stock-price-fluctuation',
    title='Stock Price Fluctuation',
    diff='Medium',
    topic='Design',
    spec=r"""
Records `(timestamp, price)` arrive in any order; a later record for the same timestamp corrects the earlier one. Support `update`, `current()` (price at the latest timestamp), `maximum()` and `minimum()`.

**Example**
```
update(1,10), update(2,5), current() → 5, maximum() → 10
update(1,3), maximum() → 5, update(4,2), minimum() → 2
```

**Constraints**
* up to `10^5` calls
""",
    test=r"""
TEST(examples) {
    StockPrice s;
    s.update(1, 10);
    s.update(2, 5);
    expectEqual(5, s.current());
    expectEqual(10, s.maximum());
    s.update(1, 3);
    expectEqual(5, s.maximum());
    s.update(4, 2);
    expectEqual(2, s.minimum());
    s.update(4, 5);
    s.update(2, 4);
    expectEqual(5, s.current());
    expectEqual(5, s.maximum());
    expectEqual(3, s.minimum());
}
""",
    versions=[
        dict(
            name='Two heaps with lazy removal',
            idea='Leave outdated records in the heaps and skip them when they reach the top.',
            approach=r"""
**Check on reading.** Every update adds the record to a max-heap and a min-heap. When reading, remove records from the top whose price is no longer the one in the map.

* Time: **O(log n)** — amortized; each record is removed at most once per heap.
* Space: **O(u)** — all `u` updates stay in the heaps until they surface.
""",
            code=r"""
class StockPrice {
    using Record = std::pair<int, int>;  // price, timestamp

    MyHashMap<int, int> priceAt;
    std::priority_queue<Record> highest;
    std::priority_queue<Record, std::vector<Record>, std::greater<>> lowest;
    int latest = 0;

public:
    void update(int timestamp, int price) {
        priceAt[timestamp] = price;
        highest.emplace(price, timestamp);
        lowest.emplace(price, timestamp);
        latest = std::max(latest, timestamp);
    }

    int current() { return priceAt.at(latest); }

    int maximum() { return top(highest); }

    int minimum() { return top(lowest); }

private:
    /** The best price that is still valid; records that were corrected later are thrown away. */
    template <typename Heap>
    int top(Heap& heap) {
        while (priceAt.at(heap.top().second) != heap.top().first) heap.pop();
        return heap.top().first;
    }
};
""",
            tc='logn',
            sc='n',
            trace=r"""
function run(O) {
  const P = {}, H = [], L = []; let l = 0; const V = () => [A.map('price at time', P), A.arr('max-heap (price at time)', H.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } }), A.arr('min-heap (price at time)', L.map(x => `${x[1]} at ${x[0]}`), { noIdx: true, hl: { 0: 'sel' } })]; A.step('No records yet.', V()); for (const [o, t, p] of O) { if (o === 'u') { P[t] = p; l = Math.max(l, t); H.push([t, p]); H.sort((a, b) => b[1] - a[1]); L.push([t, p]); L.sort((a, b) => a[1] - b[1]); A.step(`update(${t}, ${p}): add to both heaps.`, V()); } else if (o === 'current') A.step(`current() → ${P[l]}.`, V(), A.text('Result', P[l], 'ok')); else { const h = o === 'maximum' ? H : L, d = []; while (P[h[0][0]] !== h[0][1]) d.push(h.shift()); A.step(`${o}(): ${d.length ? `remove outdated ${d.map(x => `${x[1]} at ${x[0]}`).join(', ')}. ` : ''}Top is ${h[0][1]}.`, V(), A.text('Result', h[0][1], 'ok')); } }
}
A.scenario('The maximum is corrected', '8 calls', () => run([['u', 1, 10], ['u', 2, 5], ['current'], ['maximum'], ['u', 1, 3], ['maximum'], ['u', 4, 2], ['minimum']]));
""",
        ),
        dict(
            name='Sorted map of prices with counters',
            idea='Remove the old price of a corrected record from a sorted multiset.',
            approach=r"""
**Two structures.** A hash map gives the price for a timestamp. A `std::map` counts how many timestamps have each price: a correction lowers the count of the old price and raises that of the new one. The first and last keys are the extremes.

* Time: **O(log n)** — per `update`, `maximum` and `minimum`; `current` takes O(1).
* Space: **O(n)** — one entry per timestamp.
""",
            code=r"""
class StockPrice {
    MyHashMap<int, int> priceAt;
    std::map<int, int> prices;  // price -> number of timestamps with it
    int latest = 0;

public:
    void update(int timestamp, int price) {
        if (std::optional<int> old = priceAt.get(timestamp)) {
            auto entry = prices.find(*old);
            if (--entry->second == 0) prices.erase(entry);
        }
        priceAt[timestamp] = price;
        ++prices[price];
        latest = std::max(latest, timestamp);
    }

    int current() { return priceAt.at(latest); }

    int maximum() { return prices.rbegin()->first; }

    int minimum() { return prices.begin()->first; }
};
""",
            trace=r"""
function run(O) {
  const P = {}; let l = 0; const C = () => { const c = {}; Object.values(P).forEach(p => (c[p] = (c[p] || 0) + 1)); return c; }; A.step('No records yet.', A.map('price at time', P)); for (const [o, t, p] of O) { if (o === 'u') { const old = P[t]; P[t] = p; l = Math.max(l, t); A.step(old === undefined ? `update(${t}, ${p}): a new record.` : `update(${t}, ${p}): correct the price ${old}.`, A.map('price at time', P, { hl: t }), A.map('sorted prices with counts', C(), { hl: p })); } else { const k = Object.keys(C()).map(Number), r = o === 'current' ? P[l] : o === 'maximum' ? k.at(-1) : k[0]; A.step(`${o}() → ${r}.`, A.map('price at time', P, { hl: o === 'current' ? l : undefined }), A.map('sorted prices with counts', C(), { hl: o === 'current' ? undefined : r }), A.text('Result', r, 'ok')); } }
}
A.scenario('The maximum is corrected', '8 calls', () => run([['u', 1, 10], ['u', 2, 5], ['current'], ['maximum'], ['u', 1, 3], ['maximum'], ['u', 4, 2], ['minimum']]));
A.scenario('Late record', '6 calls', () => run([['u', 5, 7], ['u', 3, 9], ['current'], ['maximum'], ['u', 5, 9], ['minimum']]));
""",
        ),
    ],
)
