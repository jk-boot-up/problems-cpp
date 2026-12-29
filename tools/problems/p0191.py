"""191. Number of 1 Bits"""

PROBLEM = dict(
    num=191,
    slug='number-of-1-bits',
    title='Number of 1 Bits',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return the number of set bits (`1`s) in the binary representation of a positive integer `n` (its Hamming weight).

**Example**
```
n = 11 (1011)            → 3
n = 128 (10000000)       → 1
n = 2147483645           → 30
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static NumberOf1Bits solution;

static void counts(int n, int expected) { expectEqual(expected, solution.hammingWeight(n)); }

TEST(countsTable) {
    counts(11, 3);
    counts(128, 1);
    counts(2147483645, 30);
    counts(1, 1);
}
""",
    versions=[
        dict(
            name='Check all 32 bits',
            idea='Test each of the 32 bits with a shift and a mask.',
            approach=r"""
**Bit loop.** For `i = 0..31`, add `(n >> i) & 1`, with `n` read as `unsigned`.

* Time: **O(1)** — always 32 iterations.
* Space: **O(1)** — a counter.
""",
            code=r"""
class NumberOf1Bits {
public:
    int hammingWeight(int n) {
        int count = 0;
        for (int i = 0; i < 32; ++i) count += static_cast<int>(static_cast<unsigned>(n) >> i) & 1;
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  const b = n.toString(2).padStart(8, '0').split(''); let count = 0;
  for (let i = 7; i >= 0; i--) { count += +b[i]; A.step(`Bit ${7 - i}: ${b[i]}. Count = ${count}.`, A.arr('n (low 8 bits)', b, { noIdx: true, hl: { [i]: b[i] === '1' ? 'ok' : 'dim' } })); }
  A.step(`${count} set bits (the remaining 24 bits are 0 and are checked the same way).`, A.text('Result', count, 'ok'));
}
A.scenario('n = 11', '1011', () => run(11));
""",
        ),
        dict(
            name='Clear lowest set bit',
            idea='n & (n − 1) clears the lowest set bit, so count how many times you can do that before n is 0.',
            approach=r"""
**Brian Kernighan's trick.** `n & (n - 1)` turns off the lowest 1-bit. Loop until `n == 0`, counting iterations.

* Time: **O(k)** — k is the number of set bits (at most 32).
* Space: **O(1)** — a counter.
""",
            code=r"""
class NumberOf1Bits {
public:
    int hammingWeight(int n) {
        int count = 0;
        while (n != 0) {
            n &= n - 1;
            ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  let count = 0;
  const show = x => x.toString(2).padStart(8, '0').split('');
  A.step(`n = ${n}. Each n & (n − 1) clears the lowest 1-bit.`, A.arr('n', show(n), { noIdx: true, hl: Object.fromEntries(show(n).map((c, i) => [i, c === '1' ? 'sel' : ''])) }), A.vars({ count }));
  while (n) {
    const low = n & -n, pos = 7 - Math.log2(low);
    A.step(`The lowest 1-bit is the one worth ${low}. Clear it with n & (n − 1).`, A.arr('n', show(n), { noIdx: true, hl: { [pos]: 'bad' } }), A.vars({ count }));
    n &= n - 1; count++;
    A.step(`n is now ${n}; count = ${count}.`, A.arr('n', show(n), { noIdx: true }), A.vars({ count }));
  }
  A.step(`n is 0, so there were ${count} set bits.`, A.text('Result', count, 'ok'));
}
A.scenario('n = 11', '1011', () => run(11));
""",
        ),
    ],
)
