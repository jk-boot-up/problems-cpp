"""190. Reverse Bits"""

PROBLEM = dict(
    num=190,
    slug='reverse-bits',
    title='Reverse Bits',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Reverse the bits of a 32-bit **unsigned** integer (it arrives in an `int`, so the top bit may be the sign bit).

**Example**
```
Input:  00000010100101000001111010011100   (43261596)
Output: 00111001011110000010100101000000   (964176192)
```

**Constraints**
* The input is a 32-bit binary value.

**Follow-up:** if called many times, how would you optimize it?
""",
    test=r"""
static ReverseBits solution;

TEST(example1) { expectEqual(964176192, solution.reverseBits(43261596)); }

TEST(highBit) { expectEqual(-1073741825, solution.reverseBits(0b11111111111111111111111111111101)); }

TEST(one) { expectEqual(INT_MIN, solution.reverseBits(1)); }
""",
    versions=[
        dict(
            name='Swap halves (divide and conquer)',
            idea='Swap the two 16-bit halves, then the bytes in each half, then the nibbles, pairs and single bits.',
            approach=r"""
**Masks.** Five mask-and-shift steps swap blocks of 16, 8, 4, 2 and 1 bits. After all five, every bit has moved to its mirror position.

* Time: **O(1)** — five constant steps.
* Space: **O(1)** — one int.
""",
            code=r"""
class ReverseBits {
public:
    int reverseBits(int n) {
        n = static_cast<int>(static_cast<unsigned>(n) >> 16) | (n << 16);
        n = static_cast<int>(static_cast<unsigned>(n & 0xff00ff00) >> 8) | ((n & 0x00ff00ff) << 8);
        n = static_cast<int>(static_cast<unsigned>(n & 0xf0f0f0f0) >> 4) | ((n & 0x0f0f0f0f) << 4);
        n = static_cast<int>(static_cast<unsigned>(n & 0xcccccccc) >> 2) | ((n & 0x33333333) << 2);
        n = static_cast<int>(static_cast<unsigned>(n & 0xaaaaaaaa) >> 1) | ((n & 0x55555555) << 1);
        return n;
    }
};
""",
            trace=r"""
function run(n) {
  let b = n.toString(2).padStart(32, '0').split('');
  A.step('Swap ever smaller blocks: halves, bytes, nibbles, pairs, then single bits.', A.arr('bits', b, { noIdx: true }));
  for (const size of [16, 8, 4, 2, 1]) {
    const nb = []; for (let i = 0; i < 32; i += 2 * size) nb.push(...b.slice(i + size, i + 2 * size), ...b.slice(i, i + size));
    b = nb;
    A.step(`Swap neighbouring blocks of ${size} bit${size > 1 ? 's' : ''}.`, A.arr('bits', b, { noIdx: true, hl: Object.fromEntries(b.map((_, i) => [i, Math.floor(i / size) % 2 ? 'alt' : 'sel'])) }));
  }
  A.step(`Result: ${parseInt(b.join(''), 2)}.`, A.text('Result', parseInt(b.join(''), 2), 'ok'));
}
A.scenario('43261596', 'n = 43261596', () => run(43261596));
""",
        ),
        dict(
            name='Bit-by-bit shifting',
            idea='Shift bits out of n from the right and into the result from the left, 32 times.',
            approach=r"""
**Shift and build.** 32 times: shift `result` left, add `n & 1`, then shift `n` right as an `unsigned` value, so that zeros come in from the left.

* Time: **O(1)** — always 32 iterations.
* Space: **O(1)** — one int.
""",
            code=r"""
class ReverseBits {
public:
    int reverseBits(int n) {
        int result = 0;
        for (int i = 0; i < 32; ++i) {
            result = (result << 1) | (n & 1);
            n = static_cast<int>(static_cast<unsigned>(n) >> 1);
        }
        return result;
    }
};
""",
            trace=r"""
function run(n) {
  const bits = n.toString(2).padStart(32, '0').split(''), res = new Array(32).fill('');
  A.step('Take bits off the right end of n and push them onto the right end of the result. After 32 moves, the order is reversed.', A.arr('n', bits, { noIdx: true }), A.arr('result', res, { noIdx: true }));
  for (let i = 0; i < 32; i++) {
    res[i] = bits[31 - i];
    if (i < 6 || i > 28) A.step(`Step ${i + 1}: bit ${i} of n (${bits[31 - i]}) becomes bit ${31 - i} of the result.`, A.arr('n', bits, { noIdx: true, hl: { [31 - i]: 'cur' } }), A.arr('result', res, { noIdx: true, hl: { [i]: 'ok' } }));
    else if (i === 6) A.step('… the same for the middle bits …', A.arr('result', res, { noIdx: true }));
  }
  A.step(`Result: ${parseInt(res.join(''), 2)}.`, A.arr('result', res, { noIdx: true, hl: res.map((_, i) => [i, 'ok']) }), A.text('Result', parseInt(res.join(''), 2), 'ok'));
}
A.scenario('43261596', 'n = 43261596', () => run(43261596));
""",
        ),
    ],
)
