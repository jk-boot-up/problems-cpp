"""60. Permutation Sequence"""

PROBLEM = dict(
    num=60,
    slug='permutation-sequence',
    title='Permutation Sequence',
    diff='Hard',
    topic='Math',
    spec=r"""
The permutations of `1..n`, listed in lexicographic order, are numbered from 1. Return the `k`-th one as a string.

**Example**
```
n = 3, k = 3 → "213",   n = 4, k = 9 → "2314",   n = 3, k = 1 → "123"
```

**Constraints**
* `1 <= n <= 9`; `1 <= k <= n!`
""",
    test=r"""
static PermutationSequence solution;

static void finds(int n, int k, const std::string& expected) { expectEqual(expected, solution.getPermutation(n, k)); }

TEST(findsTable) {
    finds(3, 3, "213");
    finds(4, 9, "2314");
    finds(3, 1, "123");
    finds(3, 6, "321");
    finds(9, 362880, "987654321");
}
""",
    versions=[
        dict(
            name='Step from one order to the next',
            idea='Begin with the sorted digits and go to the next permutation k - 1 times.',
            approach=r"""
**Counting through.** Every step produces the next larger order. For large `k`, almost all `n!` orders are built, although only the last one is needed.

* Time: **O(n · k)** — with `k` up to `n!`.
* Space: **O(n)** — the digits.
""",
            code=r"""
class PermutationSequence {
public:
    std::string getPermutation(int n, int k) {
        std::string digits = std::string("123456789").substr(0, n);
        for (int step = 1; step < k; ++step) next(digits);
        return digits;
    }

private:
    void next(std::string& a) {
        int i = std::ssize(a) - 2;
        while (a[i] > a[i + 1]) --i;
        int j = std::ssize(a) - 1;
        while (a[j] < a[i]) --j;
        swap(a, i, j);
        for (int l = i + 1, r = std::ssize(a) - 1; l < r; ++l, --r) swap(a, l, r);
    }

    void swap(std::string& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, k) {
  let a = [...'123456789'.slice(0, n)]; A.step(`Order 1 of ${[...Array(n).keys()].reduce((x, y) => x * (y + 1), 1)}.`, A.chars('digits', a), A.vars({ order: 1, k })); for (let s = 2; s <= k; s++) { let i = n - 2; while (a[i] > a[i + 1]) i--; let j = n - 1; while (a[j] < a[i]) j--; const x = a[i], y = a[j]; [a[i], a[j]] = [a[j], a[i]]; a = [...a.slice(0, i + 1), ...a.slice(i + 1).reverse()]; A.step(`Order ${s}: ${y} replaces ${x} at place ${i}, the rest is as small as possible.`, A.chars('digits', a, { hl: { [i]: 'cur' } }), A.vars({ order: s, k })); } A.step(`${a.join('')}.`, A.text('Result', a.join(''), 'ok'));
}
A.scenario('Four digits', 'n = 4, k = 9', () => run(4, 9));
A.scenario('Last order', 'n = 3, k = 6', () => run(3, 6));
""",
        ),
        dict(
            name='Factorial number system',
            idea="Factorials tell how many permutations start with each digit; pick digits one by one with k's factorial-base digits.",
            approach=r"""
**Skip whole blocks.** With `m` digits left, each choice of first digit starts a block of `(m-1)!` permutations. Using zero-based `k`, the
block index is `k / (m-1)!`: take that remaining digit, set `k %= (m-1)!`, and repeat.

* Time: **O(n²)** — n picks, each removing from a list of up to n digits.
* Space: **O(n)** — the remaining digits.
""",
            code=r"""
class PermutationSequence {
public:
    std::string getPermutation(int n, int k) {
        std::vector<int> digits;
        std::vector<int> fact(n + 1);
        fact[0] = 1;
        for (int i = 1; i <= n; ++i) {
            digits.push_back(i);
            fact[i] = fact[i - 1] * i;
        }
        std::string out;
        --k;
        for (int m = n; m >= 1; --m) {
            int block = k / fact[m - 1];
            out += std::to_string(digits[block]);
            digits.erase(digits.begin() + block);
            k %= fact[m - 1];
        }
        return out;
    }
};
""",
            trace=r"""
function run(n, k) {
  const digits = [...Array(n)].map((_, i) => i + 1), fact = [1]; for (let i = 1; i <= n; i++) fact.push(fact[i - 1] * i);
  let kk = k - 1, out = '';
  A.step(`Use zero-based k = ${kk}. With m digits left, each possible first digit covers (m − 1)! permutations.`, A.arr('remaining digits', digits), A.vars({ k: kk }));
  for (let m = n; m >= 1; m--) {
    const block = Math.floor(kk / fact[m - 1]), d = digits[block];
    A.step(`${m} digits left: each block has ${fact[m - 1]} permutations. ${kk} ÷ ${fact[m - 1]} = ${block}, so take ${d}.`, A.arr('remaining digits', digits, { hl: { [block]: 'ok' } }), A.vars({ k: kk, output: out + d }));
    digits.splice(block, 1); out += d; kk %= fact[m - 1];
  }
  A.step(`The ${k}th permutation is ${out}.`, A.text('Result', out, 'ok'));
}
A.scenario('n = 4, k = 9', 'the 9th permutation of 1234', () => run(4, 9));
""",
        ),
    ],
)
