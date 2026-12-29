"""405. Convert a Number to Hexadecimal"""

PROBLEM = dict(
    num=405,
    slug='convert-a-number-to-hexadecimal',
    title='Convert a Number to Hexadecimal',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return the 32-bit number `num` in hexadecimal notation with lowercase letters and without leading zeros. Negative numbers use two's complement. Library methods for this conversion are not allowed.

**Example**
```
26 → "1a"
-1 → "ffffffff"
```

**Constraints**
* `-2^31 <= num <= 2^31 - 1`
""",
    test=r"""
static ToHex solution;

TEST(examples) {
    expectEqual("1a", solution.toHex(26));
    expectEqual("ffffffff", solution.toHex(-1));
    expectEqual("0", solution.toHex(0));
    expectEqual("80000000", solution.toHex(INT_MIN));
}
""",
    versions=[
        dict(
            name='Divide by 16',
            idea='Convert to an unsigned value first and collect the remainders.',
            approach=r"""
**Arithmetic.** Two's complement means that a negative number stands for `num + 2^32`. With this positive `long long`, the usual conversion by division works.

* Time: **O(1)** — at most eight divisions.
* Space: **O(1)**
""",
            code=r"""
class ToHex {
public:
    std::string toHex(int num) {
        long long value = num < 0 ? num + (1LL << 32) : num;
        std::string out = "";
        do {
            int digit = static_cast<int>(value % 16);
            out = std::string(1, static_cast<char>(digit < 10 ? '0' + digit : 'a' + digit - 10)) + out;
            value /= 16;
        } while (value > 0);
        return out;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(x) {
  let v = x < 0 ? x + 2 ** 32 : x, o = ''; A.step(x < 0 ? `${x} is negative: add 2 to the power of 32.` : `${x} is not negative.`, A.vars({ value: v })); do { const d = v % 16, q = Math.floor(v / 16); o = d.toString(16) + o; A.step(`${v} = 16 · ${q} + ${d}: digit ${d.toString(16)}.`, A.chars('result', o, { hl: { 0: 'ok' } }), A.vars({ value: q })); v = q; } while (v); A.step('The value is 0.', A.vars({ value: 0 })); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Positive number', '700', () => run(700));
A.scenario('Negative number', '-20', () => run(-20));
""",
        ),
        dict(
            name='Four bits per digit',
            idea='Each hexadecimal digit stands for exactly four bits.',
            approach=r"""
**Mask and shift.** `num & 15` gives the last four bits, and shifting it as an `unsigned` number moves it to the right and fills with zeros, also for negative numbers. After at most eight digits, 0 is left. The digits come out from right to left.

* Time: **O(1)** — at most eight digits.
* Space: **O(1)**
""",
            code=r"""
class ToHex {
public:
    std::string toHex(int num) {
        if (num == 0) return "0";
        std::string out;
        for (; num != 0; num = static_cast<int>(static_cast<unsigned>(num) >> 4))
            out += std::string("0123456789abcdef")[num & 15];
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(x) {
  let u = x >>> 0, o = ''; const B = v => v.toString(2).padStart(32, '0').match(/.{4}/g), all = B(u); A.step(`${x} in groups of four bits.`, A.arr('bits', all, { noIdx: true })); for (let k = 7; u; k--) { const d = u & 15, h = d.toString(16); o = h + o; A.step(`Last group ${d.toString(2).padStart(4, '0')} = ${d}: digit ${h}.`, A.arr('bits', all, { noIdx: true, hl: { [k]: 'cur', ...Object.fromEntries([...Array(7 - k).keys()].map(i => [k + 1 + i, 'ok'])) } }), A.chars('result', o, { hl: { 0: 'ok' } })); u = Math.floor(u / 16); } A.step('Only zeros are left.', A.arr('bits', all, { noIdx: true })); A.step(`${o}.`, A.text('Result', o, 'ok'));
}
A.scenario('Positive number', '700', () => run(700));
A.scenario('Negative number', '-20', () => run(-20));
""",
        ),
    ],
)
