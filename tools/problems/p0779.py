"""779. K-th Symbol in Grammar"""

PROBLEM = dict(
    num=779,
    slug='k-th-symbol-in-grammar',
    title='K-th Symbol in Grammar',
    diff='Medium',
    topic='Recursion',
    spec=r"""
Row 1 is `0`. Each next row replaces every `0` with `01` and every `1` with `10`. Return the `k`-th (1-indexed) symbol of row `n`.

**Example**
```
row 1: 0
row 2: 01
row 3: 0110
row 4: 01101001
n = 2, k = 2 → 1;   n = 4, k = 5 → 1
```

**Constraints**
* `1 <= n <= 30`, `1 <= k <= 2^(n-1)`
""",
    test=r"""
static KthSymbolInGrammar solution;

static void symbol(int n, int k, int expected) { expectEqual(expected, solution.kthGrammar(n, k)); }

TEST(symbolTable) {
    symbol(1, 1, 0);
    symbol(2, 1, 0);
    symbol(2, 2, 1);
    symbol(3, 3, 1);
    symbol(3, 4, 0);
    symbol(4, 5, 1);
    symbol(30, 434991989, 0);
}

TEST(matchesBuiltRows) {
    std::string row = std::string("0");
    for (int n = 1; n <= 10; ++n) {
        for (int k = 1; k <= std::ssize(row); ++k) expectEqual(row[k - 1] - '0', solution.kthGrammar(n, k));
        std::string next;
        for (char c : row) next += c == '0' ? std::string("01") : "10";
        row = next;
    }
}
""",
    versions=[
        dict(
            name='Recursion on the parent',
            idea='Look up the parent symbol in the row above; flip it if k is a right child.',
            approach=r"""
**Recursion.** `kth(n, k)`: row 1 is 0. Otherwise the parent is `kth(n - 1, (k + 1) / 2)`; an odd `k` is a left child (same symbol), an
even `k` a right child (flipped).

* Time: **O(n)** — one call per row.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class KthSymbolInGrammar {
public:
    int kthGrammar(int n, int k) {
        if (n == 1) return 0;
        int parent = kthGrammar(n - 1, (k + 1) / 2);
        return k % 2 == 1 ? parent : 1 - parent;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, k) {
  const calls = [];
  (function go(r, kk) { calls.push([r, kk]); if (r > 1) go(r - 1, Math.ceil(kk / 2)); })(n, k);
  A.step(`kth(${n}, ${k}) asks for its parent in the row above, until row 1.`, A.stack('calls', calls.map(([r, kk]) => `kth(${r}, ${kk})`)));
  let v = 0;
  for (let i = calls.length - 1; i >= 0; i--) {
    const [r, kk] = calls[i];
    if (r === 1) { A.step('kth(1, 1) = 0.', A.vars({ value: 0 })); continue; }
    v = kk % 2 ? v : 1 - v;
    A.step(`kth(${r}, ${kk}): k is ${kk % 2 ? 'odd, a left child: copy' : 'even, a right child: flip'} → ${v}.`, A.stack('calls', calls.slice(0, i + 1).map(([a, b]) => `kth(${a}, ${b})`)), A.vars({ value: v }));
  }
  A.step(`Answer: ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Row 4', 'n = 4, k = 5', () => run(4, 5));
""",
        ),
        dict(
            name='Parity of the bits of k − 1',
            idea='Each step right in the binary expansion of k − 1 flips the symbol, so the answer is the parity of its 1-bits.',
            approach=r"""
**Parent chain.** Symbol `k-1` (0-indexed) of a row comes from symbol `(k-1)/2` of the row above: a left child copies its parent, a
right child flips it. Reading `k-1` in binary from the top, every 1-bit is a "right child" step and flips the symbol. So the answer is the
parity of the number of 1-bits in `k-1`; `n` does not matter.

* Time: **O(1)** — a bit count.
* Space: **O(1)**.
""",
            code=r"""
class KthSymbolInGrammar {
public:
    int kthGrammar(int /* n */, int k) { return std::popcount(static_cast<unsigned>(k - 1)) & 1; }
};
""",
            trace=r"""
function run(n, k) {
  let row = '0'; const rows = [row]; for (let i = 1; i < n; i++) { row = [...row].map(c => (c === '0' ? '01' : '10')).join(''); rows.push(row); }
  A.step(`Row 1 is 0; each 0 becomes 01 and each 1 becomes 10. Find symbol ${k} of row ${n}.`, ...rows.map((r, i) => A.chars(`row ${i + 1}`, r)));
  let idx = k - 1; const path = [];
  for (let r = n; r >= 1; r--) { path.unshift([r, idx]); idx = Math.floor(idx / 2); }
  path.forEach(([r, i], p) => { if (p === 0) A.step(`Row 1, index 0: the root, 0.`, A.chars('row 1', rows[0], { hl: { 0: 'cur' } })); else A.step(`Row ${r}, index ${i}: a ${i % 2 ? 'right child, which flips' : 'left child, which copies'} its parent → ${rows[r - 1][i]}.`, A.chars(`row ${r}`, rows[r - 1], { hl: { [i]: i % 2 ? 'alt' : 'cur' } })); });
  const bits = (k - 1).toString(2), ones = [...bits].filter(c => c === '1').length;
  A.step(`k − 1 = ${k - 1} = ${bits} in binary has ${ones} one-bit${ones === 1 ? '' : 's'} (right turns), so the symbol is ${ones % 2}.`, A.text('Result', ones % 2, 'ok'));
}
A.scenario('Row 4', 'n = 4, k = 5', () => run(4, 5));
A.scenario('Row 5', 'n = 5, k = 12', () => run(5, 12));
""",
        ),
    ],
)
