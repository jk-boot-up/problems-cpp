"""682. Baseball Game"""

PROBLEM = dict(
    num=682,
    slug='baseball-game',
    title='Baseball Game',
    diff='Easy',
    topic='Stack',
    spec=r"""
Process operations: an integer records that score; `"+"` records the sum of the previous two scores; `"D"` records double the previous score;
`"C"` removes the previous score. Return the sum of the remaining scores.

**Example**
```
["5","2","C","D","+"] → 30,   ["5","-2","4","C","D","9","+","+"] → 27
```

**Constraints**
* `1 <= operations.length <= 1000`
""",
    test=r"""
static BaseballGame solution;

TEST(examples) {
    expectEqual(30, solution.calPoints({"5", "2", "C", "D", "+"}));
    expectEqual(27, solution.calPoints({"5", "-2", "4", "C", "D", "9", "+", "+"}));
    expectEqual(0, solution.calPoints({"1", "C"}));
}
""",
    versions=[
        dict(
            name='Score stack',
            idea="A stack of valid scores: numbers push, '+' adds the top two, 'D' doubles the top, 'C' pops.",
            approach=r"""
**Stack.** Apply each operation to a stack of scores, then sum the stack.

* Time: **O(n)** — O(1) per operation.
* Space: **O(n)** — the stack.
""",
            code=r"""
class BaseballGame {
public:
    int calPoints(const std::vector<std::string>& operations) {
        std::deque<int> stack;
        for (const std::string& op : operations) {
            if (op == "+") {
                int top = stack.front();
                stack.pop_front();
                int second = stack.front();
                stack.push_front(top);
                stack.push_front(top + second);
            } else if (op == "D") {
                stack.push_front(2 * stack.front());
            } else if (op == "C") {
                stack.pop_front();
            } else {
                stack.push_front(std::stoi(op));
            }
        }
        int sum = 0;
        for (int x : stack) sum += x;
        return sum;
    }
};
""",
            trace=r"""
function run(ops) {
  const st = [];
  ops.forEach((op, i) => {
    let msg;
    if (op === '+') { st.push(st[st.length - 1] + st[st.length - 2]); msg = `'+': record ${st[st.length - 3]} + ${st[st.length - 2]} = ${st[st.length - 1]}.`; }
    else if (op === 'D') { st.push(2 * st[st.length - 1]); msg = `'D': record double the last score, ${st[st.length - 1]}.`; }
    else if (op === 'C') { const g = st.pop(); msg = `'C': cancel the last score (${g}).`; }
    else { st.push(+op); msg = `Record ${op}.`; }
    A.step(msg, A.arr('operations', ops, { hl: { [i]: 'cur' } }), A.stack('scores', st));
  });
  const sum = st.reduce((s, x) => s + x, 0);
  A.step(`Total: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Classic', '["5","2","C","D","+"]', () => run(['5', '2', 'C', 'D', '+']));
""",
        ),
        dict(
            name='Array with a pointer',
            idea='Keep the scores and the total in plain variables.',
            approach=r"""
**Without a second pass.** The number of operations limits the number of scores, so an array is large enough. The total is updated with every operation.

* Time: **O(n)** — one step per operation.
* Space: **O(n)** — the array.
""",
            code=r"""
class BaseballGame {
public:
    int calPoints(const std::vector<std::string>& operations) {
        std::vector<int> scores(operations.size());
        int size = 0, total = 0;
        for (const std::string& op : operations) {
            if (op == "C") {
                total -= scores[--size];
                continue;
            }
            if (op == "D") {
                scores[size] = 2 * scores[size - 1];
            } else if (op == "+") {
                scores[size] = scores[size - 1] + scores[size - 2];
            } else {
                scores[size] = std::stoi(op);
            }
            total += scores[size++];
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const S = Array(O.length).fill(''); let k = 0, t = 0; A.step('Handle the operations in order.', A.arr('operations', O), A.arr('scores', S)); O.forEach((o, i) => { let m; if (o === 'C') { k--; t -= S[k]; m = `C removes ${S[k]}`; S[k] = ''; } else { S[k] = o === 'D' ? 2 * S[k - 1] : o === '+' ? S[k - 1] + S[k - 2] : +o; m = o === 'D' ? `D doubles ${S[k - 1]}: ${S[k]}` : o === '+' ? `+ adds ${S[k - 2]} and ${S[k - 1]}: ${S[k]}` : `New score ${o}`; t += S[k++]; } A.step(`${m}. Total ${t}.`, A.arr('operations', O, { hl: { [i]: 'cur' } }), A.arr('scores', S, { hl: k ? { [k - 1]: 'ok' } : {} }), A.vars({ size: k, total: t })); }); A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('All operations', '5, 2, C, D, +', () => run(['5', '2', 'C', 'D', '+']));
A.scenario('Negative score', '5, -2, 4, C, D, 9, +, +', () => run(['5', '-2', '4', 'C', 'D', '9', '+', '+']));
""",
        ),
    ],
)
