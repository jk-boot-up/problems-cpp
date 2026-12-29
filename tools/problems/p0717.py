"""717. 1-bit and 2-bit Characters"""

PROBLEM = dict(
    num=717,
    slug='1-bit-and-2-bit-characters',
    title='1-bit and 2-bit Characters',
    diff='Easy',
    topic='Array',
    spec=r"""
Characters are encoded as `0`, `10` or `11`. `bits` ends with 0. Return whether the last character must be the single `0`.

**Example**
```
[1,0,0]   → true
[1,1,1,0] → false
```

**Constraints**
* `1 <= bits.length <= 1000`
""",
    test=r"""
static OneBitCharacter solution;

TEST(examples) {
    expectTrue(solution.isOneBitCharacter({1, 0, 0}));
    expectFalse(solution.isOneBitCharacter({1, 1, 1, 0}));
    expectTrue(solution.isOneBitCharacter({0}));
    expectFalse(solution.isOneBitCharacter({0, 1, 0}));
}
""",
    versions=[
        dict(
            name='Count the ones at the end',
            idea='Only the ones directly before the last 0 matter.',
            approach=r"""
**Parity.** Every 0 ends a character. After the last 0 before them, the ones pair up as `11`. If their number is even, the final 0 stands alone; if it is odd, the last 1 takes it.

* Time: **O(n)** — in the worst case; often much shorter.
* Space: **O(1)**
""",
            code=r"""
class OneBitCharacter {
public:
    bool isOneBitCharacter(const std::vector<int>& bits) {
        int i = std::ssize(bits) - 2;
        while (i >= 0 && bits[i] == 1) --i;
        return (std::ssize(bits) - i) % 2 == 0;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(b) {
  let i = b.length - 2, n = 0; const h = { [b.length - 1]: 'cur' }; A.step('Go left from the last 0.', A.arr('bits', b, { hl: h })); while (i >= 0 && b[i] === 1) { h[i] = 'ok'; n++; A.step(`${n} one${n > 1 ? 's' : ''}.`, A.arr('bits', b, { hl: h })); i--; } A.step(i < 0 ? 'The start is reached.' : 'A 0 ends an earlier character: stop.', A.arr('bits', b, { hl: { ...h, [i]: 'bad' } })); const o = n % 2 === 0; A.step(o ? 'Even: all ones form pairs.' : 'Odd: one of them needs the last 0.', A.vars({ ones: n })); A.step(o ? 'One bit.' : 'Two bits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Even number', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
A.scenario('Two bits at the end', '[0,1,1,1,0]', () => run([0, 1, 1, 1, 0]));
""",
        ),
        dict(
            name='Jump over the characters',
            idea='A 1 starts a character of two bits, a 0 stands alone.',
            approach=r"""
**Unique decoding.** From the left, each bit tells how long the character is: move by 2 after a 1, by 1 after a 0. The question is whether the pointer lands on the last index or jumps over it.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class OneBitCharacter {
public:
    bool isOneBitCharacter(const std::vector<int>& bits) {
        int i = 0;
        while (i < std::ssize(bits) - 1) i += bits[i] + 1;
        return i == std::ssize(bits) - 1;
    }
};
""",
            trace=r"""
function run(b) {
  let i = 0; const e = b.length - 1, C = []; A.step('Decode from the left.', A.arr('bits', b)); while (i < e) { const t = b[i] === 1; C.push(b.slice(i, i + b[i] + 1).join('')); A.step(t ? 'A 1: this character has two bits.' : 'A 0: a character on its own.', A.arr('bits', b, { hl: t ? { [i]: 'cur', [i + 1]: 'cur' } : { [i]: 'ok' } }), A.arr('characters', C, { noIdx: true })); i += b[i] + 1; } const o = i === e; A.step(o ? 'The last 0 is left over.' : 'The last 0 belongs to a character of two bits.', A.arr('bits', b, { hl: { [e]: o ? 'ok' : 'bad' } })); A.step(o ? 'One bit.' : 'Two bits.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('One bit at the end', '[1,1,0,1,0,0]', () => run([1, 1, 0, 1, 0, 0]));
A.scenario('Two bits at the end', '[0,1,1,1,0]', () => run([0, 1, 1, 1, 0]));
""",
        ),
    ],
)
