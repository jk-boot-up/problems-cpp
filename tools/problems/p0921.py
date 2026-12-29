"""921. Minimum Add to Make Parentheses Valid"""

PROBLEM = dict(
    num=921,
    slug='minimum-add-to-make-parentheses-valid',
    title='Minimum Add to Make Parentheses Valid',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Return the fewest parentheses that must be inserted to make `s` valid.

**Example**
```
"())" → 1
"(((" → 3
```

**Constraints**
* `1 <= s.length <= 1000`, only `(` and `)`
""",
    test=r"""
static MinAddParentheses solution;

TEST(examples) {
    expectEqual(1, solution.minAddToMakeValid("())"));
    expectEqual(3, solution.minAddToMakeValid("((("));
    expectEqual(4, solution.minAddToMakeValid("()))(("));
    expectEqual(0, solution.minAddToMakeValid("(())"));
}
""",
    versions=[
        dict(
            name='Stack of unmatched brackets',
            idea='Cancel matching pairs on a stack; what is left needs one partner each.',
            approach=r"""
**Stack.** Push every bracket; if a `)` meets a `(` on top, remove the pair instead. The size of the stack at the end is the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MinAddParentheses {
public:
    int minAddToMakeValid(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            if (c == ')' && !stack.empty() && stack.top() == '(') stack.pop();
            else stack.push(c);
        }
        return std::ssize(stack);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const t = []; A.step('Remove matching pairs with a stack.', A.chars('s', s), A.stack('stack', t)); [...s].forEach((c, i) => { const m = c === ')' && t.at(-1) === '('; if (m) t.pop(); else t.push(c); A.step(m ? 'This ) matches the ( on top: remove both.' : `Push ${c}.`, A.chars('s', s, { hl: { [i]: m ? 'ok' : 'cur' } }), A.stack('stack', t)); }); A.step(`${t.length} brackets have no partner.`, A.text('Result', t.length, 'ok'));
}
A.scenario('Both kinds missing', '"()))(("', () => run('()))(('));
""",
        ),
        dict(
            name='Balance counter',
            idea='Count open brackets; a closing one without a partner needs a new opening one.',
            approach=r"""
**Two needs.** `open` counts opening brackets still waiting. A `)` closes one of them; if there is none, one `(` must be added. At the end, each waiting bracket needs a `)`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MinAddParentheses {
public:
    int minAddToMakeValid(const std::string& s) {
        int open = 0, added = 0;
        for (char c : s) {
            if (c == '(') ++open;
            else if (open > 0) --open;
            else ++added;
        }
        return added + open;
    }
};
""",
            trace=r"""
function run(s) {
  let o = 0, a = 0; A.step('Count the open brackets.', A.chars('s', s)); [...s].forEach((c, i) => { let t; if (c === '(') { o++; t = 'One more is open.'; } else if (o) { o--; t = 'It closes an open one.'; } else { a++; t = 'Nothing is open: one ( must be added.'; } A.step(t, A.chars('s', s, { hl: { [i]: t[0] === 'N' ? 'bad' : 'cur' } }), A.vars({ open: o, added: a })); }); A.step(`${a} added + ${o} still open = ${a + o}.`, A.text('Result', a + o, 'ok'));
}
A.scenario('Both kinds missing', '"()))(("', () => run('()))(('));
A.scenario('One closing too many', '"())"', () => run('())'));
""",
        ),
    ],
)
