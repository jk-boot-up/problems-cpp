"""1475. Final Prices With a Special Discount in a Shop"""

PROBLEM = dict(
    num=1475,
    slug='final-prices-with-a-special-discount-in-a-shop',
    title='Final Prices With a Special Discount in a Shop',
    diff='Easy',
    topic='Monotonic Stack',
    spec=r"""
Item `i` costs `prices[i]`. Its discount is `prices[j]` for the **first** `j > i` with `prices[j] <= prices[i]` (no discount if none).
Return the final prices.

**Example**
```
[8,4,6,2,3] → [4,2,4,2,3]
[1,2,3,4,5] → [1,2,3,4,5]
[10,1,1,6]  → [9,0,1,6]
```

**Constraints**
* `1 <= prices.length <= 500`
""",
    test=r"""
static FinalPrices solution;

TEST(examples) {
    expectEqual({4, 2, 4, 2, 3}, solution.finalPrices({8, 4, 6, 2, 3}));
    expectEqual({1, 2, 3, 4, 5}, solution.finalPrices({1, 2, 3, 4, 5}));
    expectEqual({9, 0, 1, 6}, solution.finalPrices({10, 1, 1, 6}));
}
""",
    versions=[
        dict(
            name='Look ahead for each price',
            idea='Search the first later price that is not higher.',
            approach=r"""
**Brute force.** The first match behind the price is the discount. Without a match, the price stays.

* Time: **O(n²)** — for increasing prices, every search runs to the end.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class FinalPrices {
public:
    std::vector<int> finalPrices(const std::vector<int>& prices) {
        std::vector<int> out = prices;
        for (int i = 0; i < std::ssize(prices); ++i) {
            int j = i + 1;
            while (j < std::ssize(prices) && prices[j] > prices[i]) ++j;
            if (j < std::ssize(prices)) out[i] -= prices[j];
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const O = a.slice(); A.step('Search a discount for each price.', A.arr('prices', a)); a.forEach((x, i) => { let j = i + 1; const S = {}; while (j < a.length && a[j] > x) S[j++] = 'bad'; const o = j < a.length; if (o) O[i] -= a[j]; A.step(o ? `${x} - ${a[j]} = ${O[i]}.` : `No later price is ${x} or lower.`, A.arr('prices', a, { hl: { ...S, ...(o ? { [j]: 'ok' } : {}), [i]: 'cur' } }), A.arr('final prices', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Mixed prices', '[8,4,6,2,3]', () => run([8, 4, 6, 2, 3]));
A.scenario('Equal prices', '[10,1,1,6]', () => run([10, 1, 1, 6]));
""",
        ),
        dict(
            name='Next smaller-or-equal with a stack',
            idea="Each item's discount is the next item to its right that costs no more; a monotonic stack finds all of them in one pass.",
            approach=r"""
**Pending items.** Keep a stack of indices still waiting for their discount (their prices increase up the stack). When a new price is `<=`
the price on top, that top item gets this discount: pop it and subtract. Then push the new index.

* Time: **O(n)** — each price is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class FinalPrices {
public:
    std::vector<int> finalPrices(const std::vector<int>& prices) {
        std::vector<int> out = prices;
        std::stack<int> stack;
        for (int j = 0; j < std::ssize(prices); ++j) {
            while (!stack.empty() && prices[stack.top()] >= prices[j]) {
                out[stack.top()] -= prices[j];
                stack.pop();
            }
            stack.push(j);
        }
        return out;
    }
};
""",
            trace=r"""
function run(prices) {
  const out = prices.slice(), st = [];
  A.step('Walk the prices. The stack holds items still waiting for a cheaper-or-equal item to their right.', A.arr('prices', prices), A.stack('waiting (index)', st));
  prices.forEach((p, j) => {
    const got = [];
    while (st.length && prices[st[st.length - 1]] >= p) { const i = st.pop(); out[i] -= p; got.push(i); }
    st.push(j);
    A.step(got.length ? `${p} is ≤ the waiting price${got.length > 1 ? 's' : ''} at ${got.join(', ')}: they get ${p} off.` : `${p}: nobody waiting is ≥ it. It starts waiting.`, A.arr('prices', prices, { hl: { [j]: 'cur', ...Object.fromEntries(got.map(i => [i, 'ok'])) } }), A.arr('final', out, { hl: Object.fromEntries(got.map(i => [i, 'ok'])) }), A.stack('waiting (index)', st));
  });
  A.step(`Items still waiting pay full price. Final: [${out}].`, A.arr('final', out));
}
A.scenario('Example', '[8,4,6,2,3]', () => run([8, 4, 6, 2, 3]));
""",
        ),
    ],
)
