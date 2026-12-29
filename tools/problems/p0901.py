"""901. Online Stock Span"""

PROBLEM = dict(
    num=901,
    slug='online-stock-span',
    title='Online Stock Span',
    diff='Medium',
    topic='Stack',
    spec=r"""
Implement `StockSpanner.next(price)`: return today's **span**, the number of consecutive days (ending today, going backward) with a price
at most today's price.

**Example**
```
next(100)=1, next(80)=1, next(60)=1, next(70)=2, next(60)=1, next(75)=4, next(85)=6
```

**Constraints**
* At most `10^4` calls.
""",
    test=r"""
TEST(example) {
    StockSpanner s;
    std::vector<int> prices = {100, 80, 60, 70, 60, 75, 85};
    std::vector<int> spans = {1, 1, 1, 2, 1, 4, 6};
    for (int i = 0; i < std::ssize(prices); ++i) expectEqual(spans[i], s.next(prices[i]));
}
""",
    versions=[
        dict(
            name='Look back day by day',
            idea='Store all prices and count backwards for each new one.',
            approach=r"""
**Direct translation.** Go back as long as the prices are not higher. Rising prices make every call walk through all days.

* Time: **O(n)** — for one call of `next` after `n` days, O(n²) for all.
* Space: **O(n)** — all prices.
""",
            code=r"""
class StockSpanner {
    std::vector<int> prices;

public:
    int next(int price) {
        prices.push_back(price);
        int span = 0;
        for (int i = std::ssize(prices) - 1; i >= 0 && prices[i] <= price; --i) ++span;
        return span;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P) {
  const L = [], O = []; A.step('No price is known yet.', A.arr('prices', L)); for (const p of P) { L.push(p); let i = L.length - 1; while (i >= 0 && L[i] <= p) i--; const s = L.length - 1 - i; O.push(s); A.step(`next(${p}): ${i >= 0 ? `the price ${L[i]} stops the search` : 'all days fit'}, span ${s}.`, A.arr('prices', L, { range: [i + 1, L.length - 1], hl: { ...(i >= 0 ? { [i]: 'bad' } : {}), [L.length - 1]: 'cur' } }), A.arr('spans', O)); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Seven days', '100, 80, 60, 70, 60, 75, 85', () => run([100, 80, 60, 70, 60, 75, 85]));
""",
        ),
        dict(
            name='Monotonic stack with spans',
            idea='A stack of (price, span) pairs; a new price absorbs every smaller-or-equal price on top, adding their spans.',
            approach=r"""
**Collapse smaller days.** Keep a decreasing stack of `(price, span)`. For a new price, pop every entry with price `<=` it and add its span to
today's span; push the result.

* Time: **O(1)** — amortized per call (each day is pushed and popped once).
* Space: **O(n)** — the stack.
""",
            code=r"""
class StockSpanner {
    std::stack<std::vector<int>> stack;  // {price, span}

public:
    int next(int price) {
        int span = 1;
        while (!stack.empty() && stack.top()[0] <= price) {
            span += std::move(stack.top())[1];
            stack.pop();
        }
        stack.push({price, span});
        return span;
    }
};
""",
            trace=r"""
A.scenario('Seven days', 'prices 100, 80, 60, 70, 60, 75, 85', () => {
  const st = [];
  for (const p of [100, 80, 60, 70, 60, 75, 85]) {
    let span = 1; const eaten = [];
    while (st.length && st[st.length - 1][0] <= p) { const [q, s] = st.pop(); span += s; eaten.push(`${q}(${s})`); }
    st.push([p, span]);
    A.step(`next(${p}): ${eaten.length ? `absorb ${eaten.join(', ')} from the stack, ` : ''}span = ${span}.`, A.stack('stack (price, span)', st.map(([q, s]) => `${q} | ${s}`)), A.text('span', span, 'ok'));
  }
});
""",
        ),
    ],
)
