"""137. Single Number II"""

PROBLEM = dict(
    num=137,
    slug='single-number-ii',
    title='Single Number II',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Every element appears **three times** except one, which appears exactly once. Find it in linear time and constant extra space.

**Example**
```
[2,2,3,2] → 3,   [0,1,0,1,0,1,99] → 99
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
""",
    test=r"""
static SingleNumberII solution;

TEST(examples) {
    expectEqual(3, solution.singleNumber({2, 2, 3, 2}));
    expectEqual(99, solution.singleNumber({0, 1, 0, 1, 0, 1, 99}));
}

TEST(negative) { expectEqual(-4, solution.singleNumber({-2, -2, 1, 1, -4, 1, -2})); }
""",
    versions=[
        dict(
            name='Count each bit position',
            idea='For each of the 32 bits, count how many numbers have it set; counts not divisible by 3 belong to the single number.',
            approach=r"""
**Per-bit sums.** For `bit = 0..31`, sum `(x >> bit) & 1` over all numbers; if the sum mod 3 is 1, set that bit in the answer.

* Time: **O(32·n)** — 32 passes, which is O(n).
* Space: **O(1)** — counters.
""",
            code=r"""
class SingleNumberII {
public:
    int singleNumber(const std::vector<int>& nums) {
        int result = 0;
        for (int bit = 0; bit < 32; ++bit) {
            int count = 0;
            for (int x : nums) count += (x >> bit) & 1;
            if (count % 3 != 0) result |= 1 << bit;
        }
        return result;
    }
};
""",
            trace=r"""
function run(a) {
  let res = 0;
  for (let bit = 0; bit < 4; bit++) {
    const cnt = a.reduce((s, x) => s + ((x >> bit) & 1), 0);
    if (cnt % 3) res |= 1 << bit;
    A.step(`Bit ${bit}: set in ${cnt} numbers. ${cnt} mod 3 = ${cnt % 3}, so the answer ${cnt % 3 ? 'has' : 'does not have'} this bit.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, (x >> bit) & 1 ? 'sel' : ''])) }), A.vars({ result: res }));
  }
  A.step(`Result: ${res} (higher bits work the same way).`, A.text('Result', res, 'ok'));
}
A.scenario('Four values', 'nums = [2,2,3,2]', () => run([2, 2, 3, 2]));
""",
        ),
        dict(
            name='Ones/twos bit counters',
            idea='Track, per bit, how many times it has been seen modulo 3 using two masks: ones and twos.',
            approach=r"""
**A mod-3 counter for every bit.** `ones` holds bits seen 1 (mod 3) times, `twos` bits seen 2 times. For each `x`:
`ones = (ones ^ x) & ~twos`, then `twos = (twos ^ x) & ~ones`. A bit seen three times is cleared from both, so `ones` ends as the answer.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two ints.
""",
            code=r"""
class SingleNumberII {
public:
    int singleNumber(const std::vector<int>& nums) {
        int ones = 0, twos = 0;
        for (int x : nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }
};
""",
            trace=r"""
function run(a) {
  let ones = 0, twos = 0;
  const b = v => (v >>> 0).toString(2).padStart(4, '0').slice(-4).split('');
  A.step('ones holds bits seen once (mod 3); twos holds bits seen twice. A third sighting clears a bit from both.', A.arr('nums', a), A.arr('ones', b(ones), { noIdx: true }), A.arr('twos', b(twos), { noIdx: true }));
  a.forEach((x, i) => {
    ones = (ones ^ x) & ~twos; twos = (twos ^ x) & ~ones;
    A.step(`Add ${x}: ones = ${ones}, twos = ${twos}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr(`${x} (bits)`, b(x), { noIdx: true }), A.arr('ones', b(ones), { noIdx: true, hl: Object.fromEntries(b(ones).map((c, t) => [t, c === '1' ? 'ok' : ''])) }), A.arr('twos', b(twos), { noIdx: true, hl: Object.fromEntries(b(twos).map((c, t) => [t, c === '1' ? 'sel' : ''])) }));
  });
  A.step(`Bits seen three times have cancelled out. ones = ${ones} is the single number.`, A.text('Result', ones, 'ok'));
}
A.scenario('Four values', 'nums = [2,2,3,2]', () => run([2, 2, 3, 2]));
""",
        ),
    ],
)
