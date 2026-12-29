"""415. Add Strings"""

PROBLEM = dict(
    num=415,
    slug='add-strings',
    title='Add Strings',
    diff='Easy',
    topic='Math',
    spec=r"""
Given two non-negative integers as strings, return their sum as a string, without converting the inputs to numbers.

**Example**
```
"11"  + "123" → "134"
"456" + "77"  → "533"
"0"   + "0"   → "0"
```

**Constraints**
* `1 <= length <= 10^4`; no leading zeros except `"0"`
""",
    test=r"""
static AddStrings solution;

static void sums(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.addStrings(a, b));
}

TEST(sumsTable) {
    sums("11", "123", "134");
    sums("456", "77", "533");
    sums("0", "0", "0");
    sums("999", "1", "1000");
    sums("1", "9999", "10000");
    sums("123456789123456789", "987654321987654321", "1111111111111111110");
}
""",
    versions=[
        dict(
            name='Pad with zeros first',
            idea='Make both texts equally long, then fill an array from the right.',
            approach=r"""
**Same length.** Leading zeros do not change a number. With equal lengths, one index is enough and no conditions are needed. The array has one more place for the last carry.

* Time: **O(max(m, n))** — one step per place.
* Space: **O(max(m, n))** — padded texts and the array.
""",
            code=r"""
class AddStrings {
public:
    std::string addStrings(const std::string& num1, const std::string& num2) {
        int n = std::max(static_cast<int>(num1.size()), static_cast<int>(num2.size()));
        std::string a = std::string(n - std::ssize(num1), '0') + num1;
        std::string b = std::string(n - std::ssize(num2), '0') + num2;
        std::string sum(n + 1, '\0');
        int carry = 0;
        for (int i = n - 1; i >= 0; --i) {
            carry += a[i] - '0' + b[i] - '0';
            sum[i + 1] = static_cast<char>('0' + carry % 10);
            carry /= 10;
        }
        sum[0] = '1';
        return carry == 1 ? sum : sum.substr(1, n);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(x, y) {
  const n = Math.max(x.length, y.length), a = x.padStart(n, '0'), b = y.padStart(n, '0'), S = new Array(n + 1).fill(' '); let c = 0; A.step(x.length === y.length ? 'Both have the same length.' : 'Fill up the shorter number with zeros.', A.chars('num1', a), A.chars('num2', b)); for (let i = n - 1; i >= 0; i--) { const t = +a[i] + +b[i] + c; S[i + 1] = String(t % 10); A.step(`${a[i]} + ${b[i]} + ${c} = ${t}: write ${t % 10}, carry ${t > 9 ? 1 : 0}.`, A.chars('num1', a, { hl: { [i]: 'cur' } }), A.chars('num2', b, { hl: { [i]: 'cur' } }), A.chars('sum', S, { hl: { [i + 1]: 'ok' } })); c = t > 9 ? 1 : 0; } if (c) S[0] = '1'; A.step(c ? 'The last carry takes the first place.' : 'The first place stays unused.', A.chars('sum', S)); const r = S.join('').trim(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Different lengths', '456 + 77', () => run('456', '77'));
A.scenario('One more place', '999 + 1', () => run('999', '1'));
""",
        ),
        dict(
            name='Digit-by-digit with carry',
            idea='Grade-school addition from the last digit, carrying as you go.',
            approach=r"""
**Column addition.** Walk both strings from the right, adding digits and the carry. A missing digit counts as 0. Keep going while
either string has digits or a carry is left, then reverse the built string.

* Time: **O(max(m, n))** — one step per digit of the longer number.
* Space: **O(max(m, n))** — the result.
""",
            code=r"""
class AddStrings {
public:
    std::string addStrings(const std::string& num1, const std::string& num2) {
        std::string sb;
        int i = std::ssize(num1) - 1, j = std::ssize(num2) - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += num1[i--] - '0';
            if (j >= 0) sum += num2[j--] - '0';
            sb += static_cast<char>('0' + sum % 10);
            carry = sum / 10;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
""",
            trace=r"""
function run(a, b) {
  let i = a.length - 1, j = b.length - 1, carry = 0, out = '';
  A.step(`Add "${a}" and "${b}" column by column from the right.`, A.chars('num1', a), A.chars('num2', b));
  while (i >= 0 || j >= 0 || carry) {
    const x = i >= 0 ? +a[i] : 0, y = j >= 0 ? +b[j] : 0, s = x + y + carry;
    out = (s % 10) + out;
    A.step(`${x} + ${y} + carry ${carry} = ${s}: write ${s % 10}, carry ${Math.floor(s / 10)}.`, A.chars('num1', a, i >= 0 ? { hl: { [i]: 'cur' } } : {}), A.chars('num2', b, j >= 0 ? { hl: { [j]: 'cur' } } : {}), A.chars('sum', out, { hl: { 0: 'ok' } }));
    carry = Math.floor(s / 10); i--; j--;
  }
  A.step(`Result: ${out}.`, A.text('Result', out, 'ok'));
}
A.scenario('Different lengths', '"456" + "77"', () => run('456', '77'));
A.scenario('Carry grows the number', '"999" + "1"', () => run('999', '1'));
""",
        ),
    ],
)
