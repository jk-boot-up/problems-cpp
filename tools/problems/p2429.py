"""2429. Minimize XOR"""

PROBLEM = dict(
    num=2429,
    slug='minimize-xor',
    title='Minimize XOR',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Find the number `x` that has as many 1 bits as `num2` and for which `x XOR num1` is smallest.

**Example**
```
num1 = 3, num2 = 5  → 3
num1 = 1, num2 = 12 → 3
```

**Constraints**
* `1 <= num1, num2 <= 10^9`
""",
    test=r"""
static MinimizeXor solution;

TEST(examples) {
    expectEqual(3, solution.minimizeXor(3, 5));
    expectEqual(3, solution.minimizeXor(1, 12));
    expectEqual(24, solution.minimizeXor(25, 72));
    expectEqual(1000000000, solution.minimizeXor(1000000000, 1000000000));
    expectEqual(8, solution.minimizeXor(13, 1));
}
""",
    versions=[
        dict(
            name='Build from the top',
            idea='Copy the ones of num1 from the highest bit down, then fill the lowest zeros.',
            approach=r"""
**Two passes over the bits.** Ones of `num1` are matched from the most valuable place on while ones are left to give. If some remain afterwards, they go to the lowest free places.

* Time: **O(log n)** — 30 bits, twice.
* Space: **O(1)**
""",
            code=r"""
class MinimizeXor {
public:
    int minimizeXor(int num1, int num2) {
        int left = std::popcount(static_cast<unsigned>(num2)), x = 0;
        for (int bit = 1 << 30; bit > 0 && left > 0; bit >>= 1) {
            if ((num1 & bit) == 0) continue;
            x |= bit;
            --left;
        }
        for (int bit = 1; left > 0; bit <<= 1) {
            if ((x & bit) != 0) continue;
            x |= bit;
            --left;
        }
        return x;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(a, b) {
  const w = Math.max(a, b).toString(2).length, B = x => x.toString(2).padStart(w, '0'); let l = [...B(b)].filter(c => c === '1').length; const x = new Array(w).fill('0'), n = B(a); A.step(`${l} one${l > 1 ? 's' : ''} to place.`, A.chars('num1', n), A.chars('num2', B(b)), A.chars('x', x)); for (let i = 0; i < w && l; i++) { const o = n[i] === '1'; if (o) { x[i] = '1'; l--; } A.step(`Bit ${w - 1 - i} of num1 is ${n[i]}${o ? ': copy it' : ''}.`, A.chars('num1', n, { hl: { [i]: o ? 'ok' : 'cur' } }), A.chars('x', x, { hl: { [i]: o ? 'ok' : '' } }), A.vars({ 'ones left': l })); } for (let i = w - 1; l; i--) { const o = x[i] === '0'; if (o) { x[i] = '1'; l--; } A.step(`From below, bit ${w - 1 - i}: ${o ? 'free, set it' : 'used already'}.`, A.chars('x', x, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ 'ones left': l })); } A.step(`x = ${parseInt(x.join(''), 2)}.`, A.text('Result', parseInt(x.join(''), 2), 'ok'));
}
A.scenario('More ones needed', 'num1 = 1, num2 = 12', () => run(1, 12));
A.scenario('Fewer ones needed', 'num1 = 25, num2 = 72', () => run(25, 72));
""",
        ),
        dict(
            name='Correct the number of ones',
            idea='Start with num1 and add or remove ones at the lowest places.',
            approach=r"""
**Cheap places first.** `x = num1` would give 0. If it has too many ones, some must be removed: the lowest ones cost least. If it has too few, set the lowest zeros. `x & (x - 1)` removes the lowest one, `x | (x + 1)` sets the lowest zero.

* Time: **O(log n)** — one step per changed bit.
* Space: **O(1)**
""",
            code=r"""
class MinimizeXor {
public:
    int minimizeXor(int num1, int num2) {
        int x = num1, missing = std::popcount(static_cast<unsigned>(num2)) - std::popcount(static_cast<unsigned>(num1));
        for (; missing > 0; --missing) x |= x + 1;
        for (; missing < 0; ++missing) x &= x - 1;
        return x;
    }
};
""",
            trace=r"""
function run(a, b) {
  const w = Math.max(a, b).toString(2).length + 1, B = x => x.toString(2).padStart(w, '0'), C = x => [...B(x)].filter(c => c === '1').length; let x = a, m = C(b) - C(a); A.step(`num1 has ${C(a)} one${C(a) === 1 ? '' : 's'}, num2 has ${C(b)}.`, A.chars('num1', B(a)), A.chars('num2', B(b))); A.step(m > 0 ? `Set ${m} more.` : m < 0 ? `Remove ${-m}.` : 'The number is right.', A.chars('x', B(x))); while (m) { const y = m > 0 ? x | (x + 1) : x & (x - 1), i = [...B(y)].findIndex((c, k) => c !== B(x)[k]); A.step(`${m > 0 ? 'Set the lowest zero' : 'Remove the lowest one'}: ${B(x)} becomes ${B(y)}.`, A.chars('x', B(y), { hl: { [i]: m > 0 ? 'ok' : 'bad' } })); x = y; m -= Math.sign(m); } A.step(`x XOR num1 = ${x ^ a}.`, A.chars('x', B(x)), A.chars('num1', B(a)), A.chars('XOR', B(x ^ a))); A.step(`x = ${x}.`, A.text('Result', x, 'ok'));
}
A.scenario('More ones needed', 'num1 = 1, num2 = 12', () => run(1, 12));
A.scenario('Fewer ones needed', 'num1 = 25, num2 = 72', () => run(25, 72));
""",
        ),
    ],
)
