"""66. Plus One"""

PROBLEM = dict(
    num=66,
    slug='plus-one',
    title='Plus One',
    diff='Easy',
    topic='Math',
    spec=r"""
A large integer is given as an array of `digits` (most significant first, no leading zeros). Add one and return the resulting digits.

**Example**
```
[1,2,3] → [1,2,4],   [4,3,2,1] → [4,3,2,2],   [9] → [1,0]
```

**Constraints**
* `1 <= digits.length <= 100`; `0 <= digits[i] <= 9`
""",
    test=r"""
static PlusOne solution;

TEST(simple) { expectEqual({1, 2, 4}, solution.plusOne({1, 2, 3})); }

TEST(carry) { expectEqual({1, 3, 0, 0}, solution.plusOne({1, 2, 9, 9})); }

TEST(allNines) { expectEqual({1, 0, 0}, solution.plusOne({9, 9})); }
""",
    versions=[
        dict(
            name='Convert to a large integer',
            idea='Read the digits as a number, add 1, and split it again.',
            approach=r"""
**Large number arithmetic.** The number can have 100 digits, so `long long` is not enough, and it is stored in groups of 32 bits. The conversion between text and number costs more than the addition itself.

* Time: **O(n²)** — conversion of a long number from and to decimal text.
* Space: **O(n)** — text and number.
""",
            code=r"""
class PlusOne {
public:
    std::vector<int> plusOne(const std::vector<int>& digits) {
        std::vector<unsigned> number;  // base 2^32, lowest part first
        for (int d : digits) multiplyAdd(number, 10, d);
        multiplyAdd(number, 1, 1);
        std::vector<int> out;
        while (!number.empty()) out.push_back(divideBy10(number));
        std::reverse(out.begin(), out.end());
        return out;
    }

private:
    /** number = number * factor + carry */
    void multiplyAdd(std::vector<unsigned>& number, unsigned factor, unsigned long long carry) {
        for (unsigned& part : number) {
            carry += static_cast<unsigned long long>(part) * factor;
            part = static_cast<unsigned>(carry);
            carry >>= 32;
        }
        if (carry > 0) number.push_back(static_cast<unsigned>(carry));
    }

    /** number = number / 10; returns the remainder. */
    int divideBy10(std::vector<unsigned>& number) {
        unsigned long long rest = 0;
        for (int i = std::ssize(number) - 1; i >= 0; --i) {
            rest = rest << 32 | number[i];
            number[i] = static_cast<unsigned>(rest / 10);
            rest %= 10;
        }
        while (!number.empty() && number.back() == 0) number.pop_back();
        return static_cast<int>(rest);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(D) {
  let t = ''; A.step('Join the digits to a text.', A.arr('digits', D)); D.forEach((d, i) => { t += d; A.step(`Append ${d}.`, A.arr('digits', D, { hl: { [i]: 'cur' } }), A.text('text', t)); }); const s = String(BigInt(t) + 1n); A.step(`${t} + 1 = ${s}.`, A.text('sum', s)); A.step('Split into digits.', A.arr('Result', [...s].map(Number)));
}
A.scenario('Carry', '[1,2,9,9]', () => run([1, 2, 9, 9]));
A.scenario('Only nines', '[9,9,9]', () => run([9, 9, 9]));
""",
        ),
        dict(
            name='Carry from the right',
            idea='Add one from the right: 9s turn into 0s and carry; the first non-9 just increments.',
            approach=r"""
**Right-to-left.** From the last digit: if it is below 9, increment and return. Otherwise set it to 0 and continue left. If every digit
was 9, the answer is `1` followed by zeros.

* Time: **O(n)** — at most one pass.
* Space: **O(1)** — in place, except when a new leading digit is needed.
""",
            code=r"""
class PlusOne {
public:
    std::vector<int> plusOne(const std::vector<int>& digits) {
        std::vector<int> d = digits;
        for (int i = std::ssize(d) - 1; i >= 0; --i) {
            if (d[i] < 9) {
                ++d[i];
                return d;
            }
            d[i] = 0;
        }
        std::vector<int> out(d.size() + 1);
        out[0] = 1;
        return out;
    }
};
""",
            trace=r"""
function run(digits) {
  const d = digits.slice();
  A.step('Add one starting from the last digit.', A.arr('digits', d));
  for (let i = d.length - 1; i >= 0; i--) {
    if (d[i] < 9) { d[i]++; A.step(`${d[i] - 1} + 1 = ${d[i]}. No carry, so we are done.`, A.arr('digits', d, { hl: { [i]: 'ok' } }), A.text('Result', JSON.stringify(d), 'ok')); return; }
    d[i] = 0; A.step('9 + 1 = 10: write 0 and carry 1 to the left.', A.arr('digits', d, { hl: { [i]: 'alt' } }));
  }
  const out = [1, ...d];
  A.step('Every digit was 9, so a new leading 1 is needed.', A.arr('digits', out, { hl: { 0: 'ok' } }), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Carry', 'digits = [1,2,9,9]', () => run([1, 2, 9, 9]));
A.scenario('Edge: all nines', 'digits = [9,9,9]', () => run([9, 9, 9]));
""",
        ),
    ],
)
