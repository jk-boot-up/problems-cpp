"""2466. Count Ways To Build Good Strings"""

PROBLEM = dict(
    num=2466,
    slug='count-ways-to-build-good-strings',
    title='Count Ways To Build Good Strings',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Start with an empty string and repeatedly append either `zero` characters `0` or `one` characters `1`. Return how many different strings of length between `low` and `high` can be built, modulo `10^9 + 7`.

**Example**
```
low = 3, high = 3, zero = 1, one = 1 → 8
low = 2, high = 3, zero = 1, one = 2 → 5
```

**Constraints**
* `1 <= low <= high <= 10^5`, `1 <= zero, one <= low`
""",
    test=r"""
static CountGoodStrings solution;

TEST(examples) {
    expectEqual(8, solution.countGoodStrings(3, 3, 1, 1));
    expectEqual(5, solution.countGoodStrings(2, 3, 1, 2));
    expectEqual(1, solution.countGoodStrings(4, 5, 4, 3));
}
""",
    versions=[
        dict(
            name='Build every string',
            idea='Append both kinds of blocks recursively and count allowed lengths.',
            approach=r"""
**Recursion on the length.** From a string of some length, branch into two longer ones; stop beyond `high`.

* Time: **O(2^high)** — two choices per block.
* Space: **O(high)** — recursion depth.
""",
            code=r"""
class CountGoodStrings {
    int low = 0;
    int high = 0;
    int zero = 0;
    int one = 0;

public:
    int countGoodStrings(int low, int high, int zero, int one) {
        this->low = low;
        this->high = high;
        this->zero = zero;
        this->one = one;
        return static_cast<int>(count(0) % 1'000'000'007);
    }

private:
    long long count(int length) {
        if (length > high) return 0;
        return (length >= low ? 1 : 0) + count(length + zero) + count(length + one);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(lo, hi, z, o) {
  let t = 0; const g = []; A.step('Append a block of zeros or of ones.', A.vars({ low: lo, high: hi })); (function f(s) { if (s.length > hi) return; if (s.length >= lo) { t++; g.push(s); } if (s) A.step(`"${s}" has length ${s.length}: ${s.length >= lo ? 'good' : 'too short'}.`, A.chars('string', s), A.arr('good strings', g, { noIdx: true })); f(s + '0'.repeat(z)); f(s + '1'.repeat(o)); })(''); A.step(`${t} good strings.`, A.text('Result', t, 'ok'));
}
A.scenario('Different block sizes', 'low 2, high 3, zero 1, one 2', () => run(2, 3, 1, 2));
""",
        ),
        dict(
            name='DP over the length',
            idea='A string of length L ends with a block of zeros or a block of ones.',
            approach=r"""
**Look at the last block.** `ways[L] = ways[L - zero] + ways[L - one]`, with `ways[0] = 1`. Both groups differ in the last character, so nothing is counted twice. Add up `ways[L]` for all allowed lengths.

* Time: **O(high)** — one step per length.
* Space: **O(high)** — the table.
""",
            code=r"""
class CountGoodStrings {
public:
    int countGoodStrings(int low, int high, int zero, int one) {
        int mod = 1'000'000'007, total = 0;
        std::vector<int> ways(high + 1);
        ways[0] = 1;
        for (int len = 1; len <= high; ++len) {
            if (len >= zero) ways[len] += ways[len - zero];
            if (len >= one) ways[len] = (ways[len] + ways[len - one]) % mod;
            if (len >= low) total = (total + ways[len]) % mod;
        }
        return total;
    }
};
""",
            trace=r"""
function run(lo, hi, z, o) {
  const w = [1]; let t = 0; A.step(`Blocks of ${z} zero${z > 1 ? 's' : ''} or ${o} one${o > 1 ? 's' : ''}. The empty string is one way.`, A.arr('ways', w)); for (let L = 1; L <= hi; L++) { const a = w[L - z] || 0, b = w[L - o] || 0; w[L] = a + b; const inn = L >= lo; if (inn) t += w[L]; A.step(`Length ${L}: ${a} end with zeros, ${b} with ones: ${w[L]}${inn ? ', counted' : ', too short to count'}.`, A.arr('ways', w, { hl: { ...(L >= z ? { [L - z]: 'sel' } : {}), ...(L >= o ? { [L - o]: L - o === L - z ? 'sel' : 'alt' } : {}), [L]: inn ? 'ok' : 'cur' } }), A.vars({ total: t })); } A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Different block sizes', 'low 2, high 5, zero 1, one 2', () => run(2, 5, 1, 2));
A.scenario('Single characters', 'low 3, high 3', () => run(3, 3, 1, 1));
""",
        ),
    ],
)
