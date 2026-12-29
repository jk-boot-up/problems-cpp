"""227. Basic Calculator II"""

PROBLEM = dict(
    num=227,
    slug='basic-calculator-ii',
    title='Basic Calculator II',
    diff='Medium',
    topic='Stack',
    spec=r"""
Evaluate an expression string containing non-negative integers, `+ - * /` and spaces. Integer division truncates toward zero. The
expression is always valid and every intermediate value fits in 32 bits. Do not use `eval`.

**Example**
```
"3+2*2"      → 7
" 3/2 "      → 1
" 3+5 / 2 "  → 5
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`
""",
    test=r"""
static BasicCalculatorII solution;

static void evaluates(const std::string& s, int expected) { expectEqual(expected, solution.calculate(s)); }

TEST(evaluatesTable) {
    evaluates("3+2*2", 7);
    evaluates("3/2", 1);
    evaluates("3+5 / 2", 5);
    evaluates("14-3/2", 13);
    evaluates("1-1+1", 1);
    evaluates("0", 0);
    evaluates("2*3*4-10/3", 21);
    evaluates("1-5/2", -1);
    evaluates("42", 42);
}
""",
    versions=[
        dict(
            name='Stack of terms',
            idea='Push each term (negated for −, combined with the top for * and /) and sum the stack at the end.',
            approach=r"""
**Stack.** Read a number, then apply the operator before it: push `num` for `+`, `-num` for `-`, and replace the top with `top * num` or
`top / num` for `*` and `/`. The answer is the sum of the stack.

* Time: **O(n)** — one pass plus the final sum.
* Space: **O(n)** — up to one stacked term per number.
""",
            code=r"""
class BasicCalculatorII {
public:
    int calculate(const std::string& s) {
        std::deque<int> stack;
        int num = 0;
        char op = '+';
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (std::isdigit(c)) num = num * 10 + (c - '0');
            if ((!std::isdigit(c) && c != ' ') || i == std::ssize(s) - 1) {
                switch (op) {
                    case '+': stack.push_front(num); break;
                    case '-': stack.push_front(-num); break;
                    case '*': {
                        const int front = stack.front();
                        stack.pop_front();
                        stack.push_front(front * num);
                        break;
                    }
                    default: {
                        const int front2 = stack.front();
                        stack.pop_front();
                        stack.push_front(front2 / num);
                        break;
                    }
                }
                op = c;
                num = 0;
            }
        }
        int sum = 0;
        for (int v : stack) sum += v;
        return sum;
    }
};
""",
            trace=r"""
function run(s) {
  const st = []; let num = 0, op = '+';
  A.step('Push each finished term. * and / combine with the term on top.', A.chars('expression', s), A.stack('terms', st));
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c >= '0' && c <= '9') num = num * 10 + +c;
    if ((!(c >= '0' && c <= '9') && c !== ' ') || i === s.length - 1) {
      if (op === '+') st.push(num); else if (op === '-') st.push(-num); else if (op === '*') st.push(st.pop() * num); else st.push(Math.trunc(st.pop() / num));
      A.step(`Apply '${op}' to ${num}: the top term is now ${st[st.length - 1]}.`, A.chars('expression', s, { hl: { [i]: 'cur' } }), A.stack('terms', st));
      op = c; num = 0;
    }
  }
  const sum = st.reduce((a, b) => a + b, 0);
  A.step(`Sum of the terms: ${st.join(' + ')} = ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Precedence', '"3+2*2"', () => run('3+2*2'));
""",
        ),
        dict(
            name='Running sum with the last term',
            idea='Keep a running sum plus the last term; * and / only change the last term.',
            approach=r"""
**No stack needed.** `*` and `/` bind tighter, so they only ever change the most recent term. Keep `result` (all finished terms) and
`last` (the term being built). When an operator ends a number: for `+`/`-`, fold `last` into `result` and start a new term `±num`; for
`*`/`/`, update `last` in place. A sentinel `+` at the end flushes the final number.

* Time: **O(n)** — one pass.
* Space: **O(1)**.
""",
            code=r"""
class BasicCalculatorII {
public:
    int calculate(const std::string& s) {
        long long result = 0, last = 0, num = 0;
        char op = '+';
        for (int i = 0; i <= std::ssize(s); ++i) {
            char c = i < std::ssize(s) ? s[i] : '+';
            if (c == ' ') continue;
            if (std::isdigit(c)) {
                num = num * 10 + (c - '0');
                continue;
            }
            switch (op) {
                case '+':
                    result += last;
                    last = num;
                    break;
                case '-':
                    result += last;
                    last = -num;
                    break;
                case '*': last = last * num; break;
                default: last = last / num; break;
            }
            op = c;
            num = 0;
        }
        return static_cast<int>(result + last);
    }
};
""",
            trace=r"""
function run(s) {
  let result = 0, last = 0, num = 0, op = '+';
  A.step('Scan left to right. result holds finished terms; last is the term that * and / may still change.', A.chars('expression', s), A.vars({ result, last, op }));
  for (let i = 0; i <= s.length; i++) {
    const c = i < s.length ? s[i] : '+';
    if (c === ' ') continue;
    if (c >= '0' && c <= '9') { num = num * 10 + +c; continue; }
    let say;
    if (op === '+') { result += last; last = num; say = `'+${num}': fold the old term into result and start the term ${num}.`; }
    else if (op === '-') { result += last; last = -num; say = `'-${num}': fold the old term into result and start the term −${num}.`; }
    else if (op === '*') { last *= num; say = `'*${num}': multiply the current term → ${last}.`; }
    else { last = Math.trunc(last / num); say = `'/${num}': divide the current term (toward zero) → ${last}.`; }
    A.step(say, A.chars('expression', s, i < s.length ? { hl: { [i]: 'cur' } } : {}), A.vars({ result, last, 'next op': i < s.length ? c : 'end' }));
    op = c; num = 0;
  }
  A.step(`End of input: ${result} + ${last} = ${result + last}.`, A.text('Result', result + last, 'ok'));
}
A.scenario('Precedence', '"3+2*2"', () => run('3+2*2'));
A.scenario('Mixed', '"14-3/2"', () => run('14-3/2'));
""",
        ),
    ],
)
