"""166. Fraction to Recurring Decimal"""

PROBLEM = dict(
    num=166,
    slug='fraction-to-recurring-decimal',
    title='Fraction to Recurring Decimal',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Given two integers `numerator` and `denominator`, return the fraction as a string. If the fractional part repeats, wrap the repeating
part in parentheses.

**Example**
```
1 / 2    → "0.5"
2 / 1    → "2"
4 / 333  → "0.(012)"
1 / 6    → "0.1(6)"
-50 / 8  → "-6.25"
```

**Constraints**
* `-2^31 <= numerator, denominator <= 2^31 - 1`, `denominator != 0`
""",
    test=r"""
static FractionToDecimal solution;

TEST(examples) {
    expectEqual("0.5", solution.fractionToDecimal(1, 2));
    expectEqual("2", solution.fractionToDecimal(2, 1));
    expectEqual("0.(012)", solution.fractionToDecimal(4, 333));
    expectEqual("0.1(6)", solution.fractionToDecimal(1, 6));
    expectEqual("-6.25", solution.fractionToDecimal(-50, 8));
    expectEqual("0", solution.fractionToDecimal(0, -5));
}

TEST(extremes) {
    expectEqual("0.0000000004656612873077392578125", solution.fractionToDecimal(-1, INT_MIN));
    expectEqual("2147483648", solution.fractionToDecimal(INT_MIN, -1));
}
""",
    versions=[
        dict(
            name='Search repeated remainders in a list',
            idea='Store all remainders in order and compare each new one with them.',
            approach=r"""
**Without a map.** The division repeats as soon as a remainder occurs again. The index of the first occurrence is the place of the opening bracket. The search in the list takes longer with every digit.

* Time: **O(d²)** — `d` digits before the repetition, up to the size of the denominator.
* Space: **O(d)** — remainders and digits.
""",
            code=r"""
class FractionToDecimal {
public:
    std::string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        long long a = std::abs(static_cast<long long>(numerator)), b = std::abs(static_cast<long long>(denominator));
        std::string whole = ((numerator < 0) != (denominator < 0) ? "-" : "") + std::to_string(a / b);
        std::vector<long long> remainders;
        std::string digits;
        long long rest = a % b;
        while (rest != 0) {
            auto first = std::find(remainders.begin(), remainders.end(), rest);
            if (first != remainders.end()) {
                digits.insert(first - remainders.begin(), "(");
                digits += ')';
                break;
            }
            remainders.push_back(rest);
            digits += std::to_string(10 * rest / b);
            rest = 10 * rest % b;
        }
        return digits.empty() ? whole : whole + "." + digits;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, d) {
  const a = Math.abs(n), b = Math.abs(d), w = (n < 0 !== d < 0 && n ? '-' : '') + Math.floor(a / b), R = [], D = []; let r = a % b; A.step(`${a} / ${b} = ${Math.floor(a / b)}, remainder ${r}.`, A.text('whole part', w)); while (r && !R.includes(r)) { R.push(r); const q = Math.floor(10 * r / b); D.push(q); A.step(`${10 * r} / ${b} = ${q}, remainder ${10 * r % b}.`, A.arr('remainders', R, { hl: { [R.length - 1]: 'cur' } }), A.arr('digits', D, { hl: { [D.length - 1]: 'ok' } })); r = 10 * r % b; } let t = D.join(''); if (r) { const i = R.indexOf(r); A.step(`Remainder ${r} is already at ${i}: the digits from there on repeat.`, A.arr('remainders', R, { hl: { [i]: 'bad' } }), A.arr('digits', D, { range: [i, D.length - 1] })); t = `${t.slice(0, i)}(${t.slice(i)})`; } else A.step('The remainder is 0: the division is finished.', A.arr('digits', D)); A.step('Done.', A.text('Result', t ? `${w}.${t}` : w, 'ok'));
}
A.scenario('Repeating end', '1 / 6', () => run(1, 6));
A.scenario('Everything repeats', '4 / 333', () => run(4, 333));
A.scenario('Finite', '-50 / 8', () => run(-50, 8));
""",
        ),
        dict(
            name='Long division with a remainder map',
            idea='Long division repeats exactly when a remainder repeats; remember where each remainder first appeared.',
            approach=r"""
**Long division.** Work with `long long` absolute values (so `-2^31` does not overflow) and add the sign first. After the integer part, keep
multiplying the remainder by 10 to produce the next digit. Store each remainder with the position of the digit it produces. When a
remainder comes back, the digits from that position onward repeat forever: insert `(` there and close with `)`.

* Time: **O(d)** — `d` is the denominator; there are fewer than `d` distinct remainders.
* Space: **O(d)** — the remainder map.
""",
            code=r"""
class FractionToDecimal {
public:
    std::string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        std::string sb;
        if ((numerator < 0) ^ (denominator < 0)) sb += '-';
        long long n = std::abs(static_cast<long long>(numerator)), d = std::abs(static_cast<long long>(denominator));
        sb += std::to_string(n / d);
        long long r = n % d;
        if (r == 0) return sb;
        sb += '.';
        MyHashMap<long long, int> seenAt;
        while (r != 0) {
            std::optional<int> at = seenAt.get(r);
            if (at.has_value()) {
                sb.insert(sb.begin() + *at, '(');
                sb += ')';
                break;
            }
            seenAt[r] = static_cast<int>(sb.size());
            r *= 10;
            sb += std::to_string(r / d);
            r %= d;
        }
        return sb;
    }
};
""",
            trace=r"""
function run(num, den) {
  let s = String(Math.floor(num / den)), r = num % den;
  A.step(`Long division of ${num} by ${den}. Each remainder decides every digit after it, so a repeated remainder means repeating digits.`, A.vars({ numerator: num, denominator: den }));
  A.step(`Integer part: ${num} ÷ ${den} = ${s}, remainder ${r}.`, A.vars({ remainder: r }), A.text('Result so far', s));
  if (r === 0) { A.step('The remainder is 0, so the division is exact.', A.text('Result', s, 'ok')); return; }
  s += '.'; const seen = new Map();
  while (r !== 0 && !seen.has(r)) {
    seen.set(r, s.length); const old = r; r *= 10; const q = Math.floor(r / den); s += q;
    A.step(`Remainder ${old} is new; it produces the digit at position ${seen.get(old)}. ${r} ÷ ${den} = ${q}, next remainder ${r % den}.`, A.hashTable('remainder → position', seen, { hl: old }), A.text('Result so far', s));
    r %= den;
  }
  if (r === 0) { A.step('The remainder reached 0: the decimal ends here.', A.text('Result', s, 'ok')); return; }
  const at = seen.get(r); s = s.slice(0, at) + '(' + s.slice(at) + ')';
  A.step(`Remainder ${r} was seen before at position ${at}. Everything from there repeats, so wrap it in parentheses.`, A.hashTable('remainder → position', seen, { hl: r }), A.text('Result', s, 'ok'));
}
A.scenario('Repeating tail', '1 / 6', () => run(1, 6));
A.scenario('Pure repeat', '4 / 333', () => run(4, 333));
A.scenario('Terminating', '1 / 8', () => run(1, 8));
""",
        ),
    ],
)
