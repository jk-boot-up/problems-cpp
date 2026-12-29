"""233. Number of Digit One"""

PROBLEM = dict(
    num=233,
    slug='number-of-digit-one',
    title='Number of Digit One',
    diff='Hard',
    topic='Math',
    spec=r"""
Return how often the digit 1 occurs in all numbers from 0 to `n`.

**Example**
```
13 → 6   (1, 10, 11 twice, 12, 13)
0  → 0
```

**Constraints**
* `0 <= n <= 10^9`
""",
    test=r"""
static NumberOfDigitOne solution;

TEST(examples) {
    expectEqual(6, solution.countDigitOne(13));
    expectEqual(0, solution.countDigitOne(0));
    expectEqual(1, solution.countDigitOne(1));
    expectEqual(301, solution.countDigitOne(1000));
    expectEqual(600001, solution.countDigitOne(1000000));
}
""",
    versions=[
        dict(
            name='Look at every number',
            idea='Count the ones in each number up to n.',
            approach=r"""
**Brute force.** Split every number into its digits. For `10^9` this takes far too long.

* Time: **O(n log n)** — all digits of all numbers.
* Space: **O(1)**
""",
            code=r"""
class NumberOfDigitOne {
public:
    int countDigitOne(int n) {
        int count = 0;
        for (int i = 1; i <= n; ++i)
            for (int x = i; x > 0; x /= 10)
                if (x % 10 == 1) ++count;
        return count;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(n) {
  let c = 0; A.step(`Go through the numbers from 1 to ${n}.`, A.vars({ count: 0 })); for (let i = 1; i <= n; i++) { const s = String(i), k = [...s].filter(x => x === '1').length; c += k; A.step(`${i}: ${k || 'no'} one${k === 1 ? '' : 's'}.`, A.chars('number', s, { hl: Object.fromEntries([...s].map((x, j) => [j, x === '1' ? 'ok' : ''])) }), A.vars({ count: c })); } A.step(`${c} ones.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', 'n = 13', () => run(13));
""",
        ),
        dict(
            name='Count per decimal position',
            idea='At each position, the digit 1 appears in regular blocks; only the last block may be incomplete.',
            approach=r"""
**Split at each position.** For the place value `p`, let `high = n / (10p)`, `digit = n / p % 10` and `low = n % p`. There are `high` complete blocks with `p` ones each. In the last block: `p` more if the digit is above 1, `low + 1` if it is 1, none if it is 0.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**
""",
            code=r"""
class NumberOfDigitOne {
public:
    int countDigitOne(int n) {
        long long count = 0;
        for (long long p = 1; p <= n; p *= 10) {
            long long high = n / (10 * p), digit = n / p % 10, low = n % p;
            count += high * p;
            if (digit > 1) count += p;
            else if (digit == 1) count += low + 1;
        }
        return static_cast<int>(count);
    }
};
""",
            trace=r"""
function run(n) {
  let c = 0; const s = String(n); A.step(`Look at each digit position of ${n}.`, A.chars('n', s)); let i = s.length - 1; for (let p = 1; p <= n; p *= 10, i--) { const h = Math.floor(n / (10 * p)), d = Math.floor(n / p) % 10, l = n % p, x = d > 1 ? p : d === 1 ? l + 1 : 0; c += h * p; A.step(`Place value ${p}: ${h} complete block${h === 1 ? '' : 's'} with ${p} one${p > 1 ? 's' : ''} each.`, A.chars('n', s, { hl: { [i]: 'cur' } }), A.vars({ high: h, digit: d, low: l, count: c })); c += x; A.step(d > 1 ? `The digit ${d} is above 1: the last block is complete as well, add ${p}.` : d === 1 ? `The digit is 1: the last block has ${l} + 1 = ${x}.` : 'The digit is 0: nothing in the last block.', A.chars('n', s, { hl: { [i]: d ? 'ok' : 'bad' } }), A.vars({ count: c })); } A.step(`${c} ones.`, A.text('Result', c, 'ok'));
}
A.scenario('Two digits', 'n = 13', () => run(13));
A.scenario('Four digits', 'n = 3105', () => run(3105));
""",
        ),
    ],
)
