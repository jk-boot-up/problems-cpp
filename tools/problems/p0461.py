"""461. Hamming Distance"""

PROBLEM = dict(
    num=461,
    slug='hamming-distance',
    title='Hamming Distance',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return the number of bit positions where `x` and `y` differ.

**Example**
```
x = 1, y = 4 → 2   (0001 vs 0100)
x = 3, y = 1 → 1
```

**Constraints**
* `0 <= x, y <= 2^31 - 1`
""",
    test=r"""
static HammingDistance solution;

static void distance(int x, int y, int expected) { expectEqual(expected, solution.hammingDistance(x, y)); }

TEST(distanceTable) {
    distance(1, 4, 2);
    distance(3, 1, 1);
    distance(0, 0, 0);
    distance(0, 2147483647, 31);
    distance(7, 7, 0);
    distance(93, 73, 2);
}
""",
    versions=[
        dict(
            name='Compare the last bits',
            idea='Compare one place after the other from the right.',
            approach=r"""
**Bit by bit.** Divide both numbers by 2 until both are 0. The last bits differ if the remainders differ.

* Time: **O(1)** — at most 31 steps.
* Space: **O(1)**
""",
            code=r"""
class HammingDistance {
public:
    int hammingDistance(int x, int y) {
        int distance = 0;
        for (; x > 0 || y > 0; x /= 2, y /= 2)
            if (x % 2 != y % 2) ++distance;
        return distance;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(x, y) {
  const w = Math.max(x, y).toString(2).length, B = v => v.toString(2).padStart(w, '0'), H = {}; let d = 0; A.step('Both numbers in binary.', A.chars(`x = ${x}`, B(x)), A.chars(`y = ${y}`, B(y))); for (let i = w - 1; i >= 0; i--) { const e = B(x)[i] === B(y)[i]; if (!e) d++; H[i] = e ? 'sel' : 'bad'; A.step(e ? `Both bits are ${B(x)[i]}.` : `${B(x)[i]} and ${B(y)[i]} are different.`, A.chars(`x = ${x}`, B(x), { hl: { ...H } }), A.chars(`y = ${y}`, B(y), { hl: { ...H } }), A.vars({ distance: d })); } A.step(`${d}.`, A.text('Result', d, 'ok'));
}
A.scenario('Three places', 'x = 1, y = 4', () => run(1, 4));
A.scenario('Seven places', 'x = 93, y = 73', () => run(93, 73));
""",
        ),
        dict(
            name='XOR and count bits',
            idea='XOR leaves 1s exactly where the bits differ; count them.',
            approach=r"""
**Kernighan's trick.** `z = x ^ y` has a 1 at each differing position. `z &= z - 1` clears the lowest 1-bit; count how many times until
`z` is 0.

* Time: **O(1)** — at most 31 iterations.
* Space: **O(1)**.
""",
            code=r"""
class HammingDistance {
public:
    int hammingDistance(int x, int y) {
        int z = x ^ y, count = 0;
        while (z != 0) {
            z &= z - 1;
            ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(x, y) {
  const b = v => v.toString(2).padStart(8, '0');
  A.step(`Compare ${x} and ${y} bit by bit.`, A.chars(`x = ${x}`, b(x)), A.chars(`y = ${y}`, b(y)));
  let z = x ^ y;
  A.step(`x ^ y = ${z}: a 1 wherever the bits differ.`, A.chars('x ^ y', b(z), { hl: Object.fromEntries([...b(z)].map((c, i) => [i, c === '1' ? 'cur' : ''])) }));
  let c = 0;
  while (z) { const before = z; z &= z - 1; c++; A.step(`Clear the lowest 1-bit: ${before} → ${z}. Count = ${c}.`, A.chars('z', b(z)), A.vars({ count: c })); }
  A.step(`They differ in ${c} position${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Example', 'x = 1, y = 4', () => run(1, 4));
A.scenario('More bits', 'x = 93, y = 73', () => run(93, 73));
""",
        ),
    ],
)
