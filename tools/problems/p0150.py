"""150. Evaluate Reverse Polish Notation"""

PROBLEM = dict(
    num=150,
    slug='evaluate-reverse-polish-notation',
    title='Evaluate Reverse Polish Notation',
    diff='Medium',
    topic='Stack',
    spec=r"""
Evaluate an arithmetic expression in **Reverse Polish Notation** given as `tokens`. Operators are `+ - * /`; each operand is an
integer or a sub-expression. Division truncates toward zero. The expression is always valid and fits in 32-bit integers.

**Example 1**
```
Input:  tokens = ["2","1","+","3","*"]
Output: 9   ((2 + 1) * 3)
```

**Example 2**
```
Input:  tokens = ["4","13","5","/","+"]
Output: 6   (4 + 13 / 5)
```

**Constraints**
* `1 <= tokens.length <= 10^4`
""",
    test=r"""
static EvaluateRPN solution;

TEST(simple) { expectEqual(9, solution.evalRPN({"2", "1", "+", "3", "*"})); }

TEST(division) { expectEqual(6, solution.evalRPN({"4", "13", "5", "/", "+"})); }

TEST(longer) {
    expectEqual(22, solution.evalRPN({"10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"}));
}
""",
    versions=[
        dict(
            name='Replace step by step',
            idea='Find the first operator, calculate, and replace three entries by the result.',
            approach=r"""
**Simulation in a list.** The first operator always stands behind its two operands. The three entries become one. Moving the rest of the list costs time after each operation.

* Time: **O(n²)** — each replacement may move the rest of the list.
* Space: **O(n)** — the list.
""",
            code=r"""
class EvaluateRPN {
public:
    int evalRPN(const std::vector<std::string>& tokens) {
        std::vector<std::string> list = tokens;
        int i = 0;
        while (std::ssize(list) > 1) {
            while (std::string("+-*/").find(list[i]) == std::string::npos) ++i;
            int a = std::stoi(list[i - 2]), b = std::stoi(list[i - 1]);
            int value;
            if (list[i] == "+") {
                value = a + b;
            } else if (list[i] == "-") {
                value = a - b;
            } else if (list[i] == "*") {
                value = a * b;
            } else {
                value = a / b;
            }
            list[i - 2] = std::to_string(value);
            list.erase(list.begin() + i - 1, list.begin() + i + 1);
            --i;
        }
        return std::stoi(list.front());
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(T) {
  T = T.slice(); A.step('Search the first operator.', A.arr('tokens', T)); while (T.length > 1) { const i = T.findIndex(t => '+-*/'.includes(t)), a = +T[i - 2], b = +T[i - 1], v = T[i] === '+' ? a + b : T[i] === '-' ? a - b : T[i] === '*' ? a * b : Math.trunc(a / b) || 0; A.step(`${a} ${T[i]} ${b} = ${v}.`, A.arr('tokens', T, { hl: { [i]: 'cur', [i - 1]: 'sel', [i - 2]: 'sel' } })); T.splice(i - 2, 3, String(v)); A.step('Replace the three entries.', A.arr('tokens', T, { hl: { [i - 2]: 'ok' } })); } A.step(`${T[0]}.`, A.text('Result', T[0], 'ok'));
}
A.scenario('Sum and product', '2 1 + 3 *', () => run(['2', '1', '+', '3', '*']));
A.scenario('Division truncates', '4 13 5 / +', () => run(['4', '13', '5', '/', '+']));
""",
        ),
        dict(
            name='Operand stack',
            idea='Numbers go on a stack; an operator pops two operands, applies itself and pushes the result.',
            approach=r"""
**Stack.** Push numbers. For an operator, pop `b` then `a` (note the order), push `a op b`. The final stack holds the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the operand stack.
""",
            code=r"""
class EvaluateRPN {
public:
    int evalRPN(const std::vector<std::string>& tokens) {
        std::stack<int> stack;
        for (const std::string& t : tokens) {
            if (t == "+") {
                const int top = stack.top();
                stack.pop();
                const int top2 = stack.top();
                stack.pop();
                stack.push(top + top2);
            } else if (t == "*") {
                const int top3 = stack.top();
                stack.pop();
                const int top4 = stack.top();
                stack.pop();
                stack.push(top3 * top4);
            } else if (t == "-") {
                int b = stack.top();
                stack.pop();
                int a = stack.top();
                stack.pop();
                stack.push(a - b);
            } else if (t == "/") {
                int b = stack.top();
                stack.pop();
                int a = stack.top();
                stack.pop();
                stack.push(a / b);
            } else {
                stack.push(std::stoi(t));
            }
        }
        const int top5 = stack.top();
        stack.pop();
        return top5;
    }
};
""",
            trace=r"""
function run(tokens) {
  const st = [];
  A.step('Read tokens left to right. Numbers wait on the stack until an operator needs them.', A.arr('tokens', tokens), A.stack('stack', st));
  tokens.forEach((t, i) => {
    if ('+-*/'.includes(t) && t.length === 1) {
      const b = st.pop(), a = st.pop();
      const r = t === '+' ? a + b : t === '-' ? a - b : t === '*' ? a * b : Math.trunc(a / b);
      st.push(r);
      A.step(`'${t}': pop ${b} and ${a}, compute ${a} ${t} ${b} = ${r}, and push it.`, A.arr('tokens', tokens, { hl: { [i]: 'alt' } }), A.stack('stack', st));
    } else { st.push(+t); A.step(`Push the number ${t}.`, A.arr('tokens', tokens, { hl: { [i]: 'cur' } }), A.stack('stack', st)); }
  });
  A.step(`The value left on the stack is the answer: ${st[0]}.`, A.text('Result', st[0], 'ok'));
}
A.scenario('Simple', '["2","1","+","3","*"]', () => run(['2', '1', '+', '3', '*']));
A.scenario('Division truncates', '["4","13","5","/","+"]', () => run(['4', '13', '5', '/', '+']));
""",
        ),
    ],
)
