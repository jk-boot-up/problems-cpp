"""343. Integer Break"""

PROBLEM = dict(
    num=343,
    slug='integer-break',
    title='Integer Break',
    diff='Medium',
    topic='Math',
    spec=r"""
Break a positive integer `n` into the sum of **at least two** positive integers and maximise their product. Return that product.

**Example**
```
n = 2  → 1   (1 + 1)
n = 10 → 36  (3 + 3 + 4)
```

**Constraints**
* `2 <= n <= 58`
""",
    test=r"""
static IntegerBreak solution;

static void products(int n, int expected) { expectEqual(expected, solution.integerBreak(n)); }

TEST(productsTable) {
    products(2, 1);
    products(3, 2);
    products(4, 4);
    products(5, 6);
    products(6, 9);
    products(7, 12);
    products(8, 18);
    products(10, 36);
    products(58, 1549681956);
}
""",
    versions=[
        dict(
            name='Dynamic programming',
            idea='best[i] is the largest product for i; the first part j combines with either i − j itself or its best split.',
            approach=r"""
**DP.** `best[i] = max over j in 1..i-1 of j * max(i - j, best[i - j])`: after taking a first part `j`, either keep the rest whole or
break it further.

* Time: **O(n²)** — `n` values, each trying `n` first parts.
* Space: **O(n)** — the table.
""",
            code=r"""
class IntegerBreak {
public:
    int integerBreak(int n) {
        std::vector<int> best(n + 1);
        best[1] = 1;
        for (int i = 2; i <= n; ++i)
            for (int j = 1; j < i; ++j) best[i] = std::max(best[i], j * std::max(i - j, best[i - j]));
        return best[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n) {
  const best = new Array(n + 1).fill(0); best[1] = 1;
  A.step('best[i] = the biggest product for i, using at least two parts.', A.arr('best', best));
  for (let i = 2; i <= n; i++) {
    let arg = 1;
    for (let j = 1; j < i; j++) { const v = j * Math.max(i - j, best[i - j]); if (v > best[i]) { best[i] = v; arg = j; } }
    A.step(`best[${i}] = ${best[i]}: first part ${arg}, then ${i - arg >= best[i - arg] ? `${i - arg} whole` : `the best split of ${i - arg}`}.`, A.arr('best', best, { hl: { [i]: 'ok', [i - arg]: 'cur' } }));
  }
  A.step(`Answer: best[${n}] = ${best[n]}.`, A.text('Result', best[n], 'ok'));
}
A.scenario('Ten', 'n = 10', () => run(10));
""",
        ),
        dict(
            name='Greedy threes',
            idea='Break into as many 3s as possible, using a 4 (= 2 + 2) instead of 3 + 1 at the end.',
            approach=r"""
**Threes.** Any part `p >= 5` is better split (`2(p - 2) > p`), and `4 = 2 + 2` gives the same product, so parts are 2s and 3s. Three 2s
(product 8) lose to two 3s (product 9), so use as many 3s as possible, finishing with 2, 4 or nothing. `n = 2` and `n = 3` must still
split, giving `n - 1`.

* Time: **O(n)** — at most `n / 3` multiplications.
* Space: **O(1)**.
""",
            code=r"""
class IntegerBreak {
public:
    int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int product = 1;
        while (n > 4) {
            product *= 3;
            n -= 3;
        }
        return product * n;
    }
};
""",
            trace=r"""
function run(n) {
  A.step(`Split ${n} into parts with the largest product. Parts of 5 or more are worth splitting, and 3s beat 2s.`, A.vars({ n }));
  if (n <= 3) { A.step(`${n} must still be split into at least two parts: ${n - 1}.`, A.text('Result', n - 1, 'ok')); return; }
  const parts = []; let m = n, p = 1;
  while (m > 4) { parts.push(3); p *= 3; m -= 3; A.step(`Take a 3. ${m} left; product so far ${p}.`, A.arr('parts', parts, { hl: { [parts.length - 1]: 'cur' } }), A.vars({ left: m, product: p })); }
  parts.push(m); p *= m;
  A.step(`${m} is left. ${m === 4 ? 'Keep it as 4 (2 + 2 gives 4 too, better than 3 + 1).' : `Use it as a final ${m}.`}`, A.arr('parts', parts, { hl: { [parts.length - 1]: 'ok' } }));
  A.step(`${parts.join(' × ')} = ${p}.`, A.text('Result', p, 'ok'));
}
A.scenario('Ten', 'n = 10', () => run(10));
A.scenario('Eleven', 'n = 11', () => run(11));
""",
        ),
    ],
)
