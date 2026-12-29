"""43. Multiply Strings"""

PROBLEM = dict(
    num=43,
    slug='multiply-strings',
    title='Multiply Strings',
    diff='Medium',
    topic='Math',
    spec=r"""
Multiply two non-negative integers given as strings and return the product as a string, without converting the inputs to integers.

**Example**
```
"2" × "3" = "6",   "123" × "456" = "56088"
```

**Constraints**
* `1 <= num1.length, num2.length <= 200`; no leading zeros except "0".
""",
    test=r"""
static MultiplyStrings solution;

static void multiplies(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.multiply(a, b));
}

TEST(multipliesTable) {
    multiplies("2", "3", "6");
    multiplies("123", "456", "56088");
    multiplies("0", "52", "0");
    multiplies("999", "999", "998001");
}
""",
    versions=[
        dict(
            name='Add shifted partial products',
            idea='Multiply by one digit at a time and add the results as texts.',
            approach=r"""
**As on paper, line by line.** For each digit of `num2`, multiply the result so far by 10 (append a zero) and add `num1` as often as the digit says. Only an addition of texts is needed. Each addition creates a new text.

* Time: **O(n · (m + n))** — at most nine additions per digit of `num2`.
* Space: **O(m + n)** — the current sum.
""",
            code=r"""
class MultiplyStrings {
public:
    std::string multiply(const std::string& num1, const std::string& num2) {
        if (num1 == "0" || num2 == "0") return "0";
        std::string total = "";
        for (char digit : num2) {
            total += "0";
            for (int times = digit - '0'; times > 0; --times) total = add(total, num1);
        }
        int start = 0;
        while (total[start] == '0') ++start;
        return total.substr(start);
    }

private:
    std::string add(const std::string& a, const std::string& b) {
        std::string sum;
        int carry = 0;
        for (int i = std::ssize(a) - 1, j = std::ssize(b) - 1; i >= 0 || j >= 0 || carry > 0; --i, --j) {
            if (i >= 0) carry += a[i] - '0';
            if (j >= 0) carry += b[j] - '0';
            sum += std::to_string(carry % 10);
            carry /= 10;
        }
        std::reverse(sum.begin(), sum.end());
        return sum;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  let t = 0n; A.step('Go through the digits of num2 from the left.', A.chars('num1', a), A.chars('num2', b)); [...b].forEach((d, i) => { t *= 10n; A.step(`Append a zero: ${t}.`, A.chars('num2', b, { hl: { [i]: 'cur' } }), A.text('total', String(t))); for (let k = 1; k <= +d; k++) { t += BigInt(a); A.step(`Add ${a} (${k} of ${d}): ${t}.`, A.chars('num2', b, { hl: { [i]: 'ok' } }), A.text('total', String(t))); } }); A.step(`${a} · ${b} = ${t}.`, A.text('Result', String(t), 'ok'));
}
A.scenario('Two digits', '123 · 45', () => run('123', '45'));
A.scenario('Zero inside', '99 · 203', () => run('99', '203'));
""",
        ),
        dict(
            name='Grade-school multiplication',
            idea='Digit i of num1 times digit j of num2 lands at positions i + j and i + j + 1 of the product.',
            approach=r"""
**Position array.** The product has at most `m + n` digits. For every pair of digits, add their product at `i + j + 1` and carry into
`i + j`. Finally skip leading zeros.

* Time: **O(m·n)** — every digit pair.
* Space: **O(m + n)** — the result digits.
""",
            code=r"""
class MultiplyStrings {
public:
    std::string multiply(const std::string& num1, const std::string& num2) {
        int m = std::ssize(num1), n = std::ssize(num2);
        std::vector<int> pos(m + n);
        for (int i = m - 1; i >= 0; --i) {
            for (int j = n - 1; j >= 0; --j) {
                int sum = (num1[i] - '0') * (num2[j] - '0') + pos[i + j + 1];
                pos[i + j + 1] = sum % 10;
                pos[i + j] += sum / 10;
            }
        }
        std::string sb;
        for (int d : pos)
            if (!(sb.empty() && d == 0)) sb += std::to_string(d);
        return sb.empty() ? "0" : sb;
    }
};
""",
            trace=r"""
function run(a, b) {
  const m = a.length, n = b.length, pos = new Array(m + n).fill(0);
  A.step(`The product has at most ${m + n} digits. Digit i of "${a}" times digit j of "${b}" lands at positions i + j and i + j + 1.`, A.chars('num1', a), A.chars('num2', b), A.arr('product digits', pos));
  for (let i = m - 1; i >= 0; i--) for (let j = n - 1; j >= 0; j--) {
    const s = +a[i] * +b[j] + pos[i + j + 1]; pos[i + j + 1] = s % 10; pos[i + j] += Math.floor(s / 10);
    A.step(`${a[i]} × ${b[j]} = ${+a[i] * +b[j]}: write ${s % 10} at position ${i + j + 1}, carry ${Math.floor(s / 10)} to ${i + j}.`, A.chars('num1', a, { hl: { [i]: 'cur' } }), A.chars('num2', b, { hl: { [j]: 'cur' } }), A.arr('product digits', pos, { hl: { [i + j + 1]: 'ok', [i + j]: 'sel' } }));
  }
  const r = pos.join('').replace(/^0+/, '') || '0';
  A.step(`Drop leading zeros: ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('123 × 45', 'num1 = "123", num2 = "45"', () => run('123', '45'));
""",
        ),
    ],
)
