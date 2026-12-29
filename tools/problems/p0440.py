"""440. K-th Smallest in Lexicographical Order"""

PROBLEM = dict(
    num=440,
    slug='k-th-smallest-in-lexicographical-order',
    title='K-th Smallest in Lexicographical Order',
    diff='Hard',
    topic='Trie',
    spec=r"""
Return the `k`-th smallest number from 1 to `n` when the numbers are ordered like words in a dictionary.

**Example**
```
n = 13, k = 2 → 10   (1, 10, 11, 12, 13, 2, 3, …)
n = 1, k = 1  → 1
```

**Constraints**
* `1 <= k <= n <= 10^9`
""",
    test=r"""
static KthLexicographical solution;

TEST(examples) {
    expectEqual(10, solution.findKthNumber(13, 2));
    expectEqual(1, solution.findKthNumber(1, 1));
    expectEqual(9, solution.findKthNumber(13, 13));
    expectEqual(999999999, solution.findKthNumber(1000000000, 1000000000));
    expectEqual(17, solution.findKthNumber(100, 10));
}
""",
    versions=[
        dict(
            name='One number after another',
            idea='Compute the next number in dictionary order k - 1 times.',
            approach=r"""
**Successor.** The next number is `10x` if it exists. Otherwise go to `x + 1`; if `x` ends with 9 or equals `n`, first go up to the shorter prefix.

* Time: **O(k)** — amortized constant work per step.
* Space: **O(1)**
""",
            code=r"""
class KthLexicographical {
public:
    int findKthNumber(int n, int k) {
        long long x = 1;
        for (int i = 1; i < k; ++i) {
            if (10 * x <= n) x *= 10;
            else {
                while (x % 10 == 9 || x == n) x /= 10;
                ++x;
            }
        }
        return static_cast<int>(x);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n, k) {
  let x = 1; const S = [1]; A.step('Begin at 1.', A.arr('order', S, { noIdx: true })); for (let i = 1; i < k; i++) { const o = x; let m; if (10 * x <= n) { x *= 10; m = `One digit deeper: ${x}`; } else { let u = false; while (x % 10 === 9 || x === n) { x = Math.floor(x / 10); u = true; } x++; m = u ? `${o} is the last one with its prefix: go up, then ${x}` : `Next sibling: ${x}`; } S.push(x); A.step(`${m}.`, A.arr('order', S, { noIdx: true, hl: { [S.length - 1]: 'cur' } })); } A.step(`Number ${k} is ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up to 13', 'n = 13, k = 8', () => run(13, 8));
""",
        ),
        dict(
            name='Skip whole subtrees',
            idea='Count how many numbers share a prefix; either skip all of them or go one digit deeper.',
            approach=r"""
**A tree of digits.** The children of `x` are `10x … 10x + 9`; the dictionary order visits the tree in pre-order. The numbers with prefix `x` are `x`, then `10x … 10x + 9`, then `100x …`, each cut off at `n`. If this count is at most the remaining steps, go to the sibling `x + 1`; otherwise go down to `10x`, which is one step.

* Time: **O(log² n)** — at most 9 siblings on each of the 10 levels, with a count over the levels below.
* Space: **O(1)**
""",
            code=r"""
class KthLexicographical {
public:
    int findKthNumber(int n, int k) {
        long long x = 1;
        int steps = k - 1;
        while (steps > 0) {
            long long count = 0;
            for (long long from = x, to = x + 1; from <= n; from *= 10, to *= 10) count += std::min(n + 1LL, to) - from;
            if (count <= steps) {
                steps -= static_cast<int>(count);
                ++x;
            } else {
                --steps;
                x *= 10;
            }
        }
        return static_cast<int>(x);
    }
};
""",
            trace=r"""
function run(n, k) {
  let x = 1, s = k - 1; A.step(`Begin at 1. ${s} step${s === 1 ? '' : 's'} to go.`, A.vars({ number: 1, steps: s })); while (s) { let c = 0; const R = []; for (let a = x, b = x + 1; a <= n; a *= 10, b *= 10) { const e = Math.min(n + 1, b); c += e - a; R.push(e - 1 === a ? `${a}` : `${a}–${e - 1}`); } const o = c <= s; A.step(`Prefix ${x}: ${c} number${c === 1 ? '' : 's'}. ${o ? `Skip them all and go to ${x + 1}.` : `The target is among them: go to ${10 * x}.`}`, A.arr('numbers with this prefix', R, { noIdx: true, hl: Object.fromEntries(R.map((_, i) => [i, o ? 'bad' : 'ok'])) }), A.vars({ number: x, steps: s })); if (o) { s -= c; x++; } else { s--; x *= 10; } } A.step(`No steps left: ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('Up to 100', 'n = 100, k = 30', () => run(100, 30));
A.scenario('Up to 13', 'n = 13, k = 8', () => run(13, 8));
""",
        ),
    ],
)
