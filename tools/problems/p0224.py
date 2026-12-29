"""224. Basic Calculator"""

PROBLEM = dict(
    num=224,
    slug='basic-calculator',
    title='Basic Calculator',
    diff='Hard',
    topic='Stack',
    spec=r"""
Evaluate a valid expression string `s` containing non-negative integers, `+`, `-`, parentheses and spaces. `-` may also be unary
(e.g. `"-(2 + 3)"`). Do not use `eval`.

**Example 1**
```
Input:  s = "1 + 1"
Output: 2
```

**Example 2**
```
Input:  s = " 2-1 + 2 "
Output: 3
```

**Example 3**
```
Input:  s = "(1+(4+5+2)-3)+(6+8)"
Output: 23
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`; the result and intermediate values fit in 32-bit integers.
""",
    test=r"""
static BasicCalculator solution;

static void evaluates(const std::string& s, int expected) { expectEqual(expected, solution.calculate(s)); }

TEST(evaluatesTable) {
    evaluates("1 + 1", 2);
    evaluates(" 2-1 + 2 ", 3);
    evaluates("(1+(4+5+2)-3)+(6+8)", 23);
    evaluates("-(2 + 3)", -5);
    evaluates("1-(     -2)", 3);
    evaluates("2147483647", 2147483647);
}
""",
    versions=[
        dict(
            name='Recursion for brackets',
            idea='Each bracket is an own small calculation with a call of its own.',
            approach=r"""
**One method per level.** `sum` adds signed terms until a closing bracket or the end. A term is a number or a bracket, for which `sum` calls itself. The position is shared by all calls.

* Time: **O(n)** — each character is read once.
* Space: **O(n)** — recursion depth for nested brackets.
""",
            code=r"""
class BasicCalculator {
    std::string s;
    int pos = 0;

public:
    int calculate(const std::string& s) {
        this->s = s;
        pos = 0;
        return sum();
    }

private:
    int sum() {
        int total = 0, sign = 1;
        while (pos < std::ssize(s)) {
            char c = s[pos++];
            if (c == ')') break;
            if (c == '+') sign = 1;
            if (c == '-') sign = -1;
            if (c == '(') total += sign * sum();
            if (std::isdigit(c)) {
                int number = c - '0';
                while (pos < std::ssize(s) && std::isdigit(s[pos])) number = 10 * number + (s[pos++] - '0');
                total += sign * number;
            }
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let p = 0; const K = []; const V = (t, a) => [A.chars('s', s, { hl: Object.fromEntries([...Array(p - a).keys()].map(i => [a + i, 'cur'])) }), A.stack('waiting totals', K.slice()), A.vars({ total: t })]; const f = () => { let t = 0, g = 1; while (p < s.length) { const a = p, c = s[p++]; if (c === ' ') continue; if (c === ')') { A.step(`The bracket ends with ${t}.`, V(t, a)); break; } if (c === '+' || c === '-') { g = c === '+' ? 1 : -1; continue; } if (c === '(') { A.step('An opening bracket: start a new call.', V(t, a)); K.push(t); const x = f(); K.pop(); t += g * x; A.step(`${g > 0 ? 'Add' : 'Subtract'} the bracket ${x}: ${t}.`, V(t, a)); continue; } while (/\d/.test(s[p] || '')) p++; const n = +s.slice(a, p); t += g * n; A.step(`${g > 0 ? 'Add' : 'Subtract'} ${n}: ${t}.`, V(t, a)); } return t; }; A.step('Begin outside of all brackets.', V(0, 0)); const r = f(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Nested brackets', '(1+(4+5+2)-3)+(6+8)', () => run('(1+(4+5+2)-3)+(6+8)'));
A.scenario('Minus before a bracket', '-(2 + 3)', () => run('-(2 + 3)'));
""",
        ),
        dict(
            name='Sign stack',
            idea="Keep a running result and sign; on '(' push them and start fresh, on ')' fold the inner result back in.",
            approach=r"""
**Result + sign, with a stack for parentheses.** Read numbers digit by digit; on `+`/`-` add `sign * number` to `result` and set the
next sign. On `(`, push the current `result` and `sign`, then reset both. On `)`, finish the inner number, then
`result = pushedResult + pushedSign * result`.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the stack grows with parenthesis depth.
""",
            code=r"""
class BasicCalculator {
public:
    int calculate(const std::string& s) {
        std::stack<int> stack;
        int result = 0, number = 0, sign = 1;
        for (char c : s) {
            if (std::isdigit(c)) {
                number = number * 10 + (c - '0');
            } else if (c == '+' || c == '-') {
                result += sign * number;
                number = 0;
                sign = c == '+' ? 1 : -1;
            } else if (c == '(') {
                stack.push(result);
                stack.push(sign);
                result = 0;
                sign = 1;
            } else if (c == ')') {
                result += sign * number;
                number = 0;
                const int top = stack.top();
                stack.pop();
                const int top2 = stack.top();
                stack.pop();
                result = top * result + top2;
            }
        }
        return result + sign * number;
    }
};
""",
            trace=r"""
function run(s) {
  const st = []; let result = 0, num = 0, sign = 1;
  const v = (i, c) => [A.chars('s', s.replace(/ /g, '·'), { hl: { [i]: c } }), A.vars({ result, number: num, sign: sign > 0 ? '+' : '−' }), A.stack('saved (result, sign)', st.map((x, k) => (k % 2 ? (x > 0 ? 'sign +' : 'sign −') : 'result ' + x)))];
  A.step('Keep a running result and the sign for the next number. Parentheses save the outer state on a stack.', ...v(-1));
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c >= '0' && c <= '9') { num = num * 10 + +c; A.step(`Digit ${c}: the number being read is ${num}.`, ...v(i, 'cur')); }
    else if (c === '+' || c === '-') { result += sign * num; num = 0; sign = c === '+' ? 1 : -1; A.step(`'${c}': add the finished number to the result, which is now ${result}. The next number gets sign ${c}.`, ...v(i, 'alt')); }
    else if (c === '(') { st.push(result, sign); result = 0; sign = 1; A.step("'(': save the outer result and sign, then start fresh inside the parentheses.", ...v(i, 'sel')); }
    else if (c === ')') { result += sign * num; num = 0; const sg = st.pop(), prev = st.pop(); const inner = result; result = prev + sg * result; sign = 1; A.step(`')': the inner value is ${inner}. Combine with the saved state: ${prev} ${sg > 0 ? '+' : '−'} ${inner} = ${result}.`, ...v(i, 'ok')); }
  }
  result += sign * num;
  A.step(`Add the last number. The result is ${result}.`, A.text('Result', result, 'ok'));
}
A.scenario('Nested parentheses', 's = "(1+(4+5+2)-3)+(6+8)"', () => run('(1+(4+5+2)-3)+(6+8)'));
A.scenario('Unary minus', 's = "-(2 + 3)"', () => run('-(2 + 3)'));
""",
        ),
    ],
)
