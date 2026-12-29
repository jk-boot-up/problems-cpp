"""1672. Richest Customer Wealth"""

PROBLEM = dict(
    num=1672,
    slug='richest-customer-wealth',
    title='Richest Customer Wealth',
    diff='Easy',
    topic='Matrix',
    spec=r"""
`accounts[i][j]` is the money customer `i` has in bank `j`. Return the wealth (row total) of the richest customer.

**Example**
```
[[1,2,3],[3,2,1]]      → 6
[[1,5],[7,3],[3,5]]    → 10
```

**Constraints**
* `1 <= m, n <= 50`
""",
    test=r"""
static RichestCustomerWealth solution;

TEST(examples) {
    expectEqual(6, solution.maximumWealth({{1, 2, 3}, {3, 2, 1}}));
    expectEqual(10, solution.maximumWealth({{1, 5}, {7, 3}, {3, 5}}));
    expectEqual(17, solution.maximumWealth({{2, 8, 7}, {7, 1, 3}, {1, 9, 5}}));
}
""",
    versions=[
        dict(
            name='Store all totals',
            idea='Compute the wealth of each customer first and search the largest one.',
            approach=r"""
**Two steps.** The totals are kept in an array, although only the largest is needed. In return, the matrix may be read in any order; here, bank by bank.

* Time: **O(m · n)** — each account once.
* Space: **O(m)** — one total per customer.
""",
            code=r"""
class RichestCustomerWealth {
public:
    int maximumWealth(const std::vector<std::vector<int>>& accounts) {
        std::vector<int> wealth(accounts.size());
        for (int bank = 0; bank < std::ssize(accounts[0]); ++bank)
            for (int customer = 0; customer < std::ssize(accounts); ++customer)
                wealth[customer] += accounts[customer][bank];
        return *std::max_element(wealth.begin(), wealth.end());
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(M) {
  const W = M.map(() => 0); A.step('Rows are customers, columns are banks.', A.grid('accounts', M), A.arr('wealth', W)); for (let b = 0; b < M[0].length; b++) { M.forEach((r, c) => (W[c] += r[b])); A.step(`Add bank ${b}.`, A.grid('accounts', M, { hl: Object.fromEntries(M.map((_, c) => [`${c},${b}`, 'cur'])) }), A.arr('wealth', W)); } const m = Math.max(...W); A.step(`The largest total is ${m}.`, A.arr('wealth', W, { hl: { [W.indexOf(m)]: 'ok' } }), A.text('Result', m, 'ok'));
}
A.scenario('Three customers', '[[1,5],[7,3],[3,5]]', () => run([[1, 5], [7, 3], [3, 5]]));
A.scenario('Three banks', '[[2,8,7],[7,1,3],[1,9,5]]', () => run([[2, 8, 7], [7, 1, 3], [1, 9, 5]]));
""",
        ),
        dict(
            name='Row sums',
            idea='Sum each row and keep the largest.',
            approach=r"""
**Row sums.** Add up each row and track the maximum.

* Time: **O(mn)** — each account is read once.
* Space: **O(1)**.
""",
            code=r"""
class RichestCustomerWealth {
public:
    int maximumWealth(const std::vector<std::vector<int>>& accounts) {
        int best = 0;
        for (const std::vector<int>& customer : accounts) {
            int sum = 0;
            for (int money : customer) sum += money;
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            trace=r"""
function run(acc) {
  let best = 0; const sums = [];
  A.step('Each row is one customer. Add up their accounts.', A.grid('accounts', acc));
  acc.forEach((row, i) => { const s = row.reduce((a, b) => a + b, 0); sums.push(s); best = Math.max(best, s); A.step(`Customer ${i}: ${row.join(' + ')} = ${s}.`, A.grid('accounts', acc, { hl: Object.fromEntries(row.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('wealth', sums), A.vars({ richest: best })); });
  A.step(`The richest customer has ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Example', '[[1,5],[7,3],[3,5]]', () => run([[1, 5], [7, 3], [3, 5]]));
""",
        ),
    ],
)
