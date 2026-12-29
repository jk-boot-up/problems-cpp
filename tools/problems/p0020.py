"""20. Valid Parentheses"""

PROBLEM = dict(
    num=20,
    slug='valid-parentheses',
    title='Valid Parentheses',
    diff='Easy',
    topic='Stack',
    spec=r"""
Given a string `s` of the characters `()[]{}`, decide whether it is **valid**: every opening bracket is closed by the same type of
bracket, in the correct order, and every closing bracket has a matching opener.

**Example 1**
```
Input:  s = "()[]{}"
Output: true
```

**Example 2**
```
Input:  s = "(]"
Output: false
```

**Example 3**
```
Input:  s = "([])"
Output: true
```

**Constraints**
* `1 <= s.length <= 10^4`; only `()[]{}`.
""",
    test=r"""
static ValidParentheses solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.isValid(s)); }

TEST(checksTable) {
    checks("()[]{}", true);
    checks("(]", false);
    checks("([])", true);
    checks("([)]", false);
    checks("(((", false);
    checks(")", false);
    checks("{[]}", true);
}
""",
    versions=[
        dict(
            name='Remove inner pairs',
            idea='Delete (), [] and {} until nothing changes.',
            approach=r"""
**Work from the inside.** A valid string always contains two matching neighbours. Removing them keeps it valid. If the string becomes empty in the end, it was valid.

* Time: **O(n²)** — up to `n / 2` rounds, each over the whole string.
* Space: **O(n)** — the new strings.
""",
            code=r"""
class ValidParentheses {
public:
    bool isValid(std::string s) {
        int before;
        do {
            before = std::ssize(s);
            s = replaceAll(replaceAll(replaceAll(s, "()", ""), "[]", ""), "{}", "");
        } while (std::ssize(s) < before);
        return s.empty();
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Look for matching neighbours.', A.chars('s', s)); for (let r = 1; ; r++) { const h = {}; for (let i = 0; i + 1 < s.length; i++) if (['()', '[]', '{}'].includes(s.slice(i, i + 2))) h[i] = h[i + 1] = 'ok'; const n = Object.keys(h).length / 2; A.step(n ? `Round ${r}: ${n} pair${n > 1 ? 's' : ''} can be removed.` : `Round ${r}: no pair is left.`, A.chars('s', s || ' ', { hl: h })); if (!n) break; s = [...s].filter((_, i) => !h[i]).join(''); A.step(s ? `${s.length} characters are left.` : 'Nothing is left.', A.chars('s', s || ' ')); } A.step(s ? 'Characters remain: not valid.' : 'The string is empty: valid.', A.vars({ length: s.length })); A.step(s ? 'Not valid.' : 'Valid.', A.text('Result', !s, s ? 'bad' : 'ok'));
}
A.scenario('Nested', 's = "{[()]}()"', () => run('{[()]}()'));
A.scenario('Wrong order', 's = "([)]"', () => run('([)]'));
""",
        ),
        dict(
            name='Stack of openers',
            idea='Push every opener; each closer must match the opener on top of the stack.',
            approach=r"""
**Stack.** Push the expected closer for every opener. For a closer, the stack must be non-empty and its top must equal that closer.
At the end the stack must be empty.

* Time: **O(n)** — each character is pushed or popped once.
* Space: **O(n)** — the stack in the worst case (all openers).
""",
            code=r"""
class ValidParentheses {
public:
    bool isValid(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            switch (c) {
                case '(': stack.push(')'); break;
                case '[': stack.push(']'); break;
                case '{': stack.push('}'); break;
                default:
                    if (stack.empty() || takeTop(stack) != c) return false;
                    break;
            }
        }
        return stack.empty();
    }
};
""",
            trace=r"""
const CLOSE = { '(': ')', '[': ']', '{': '}' };
function run(s) {
  const st = [];
  A.step('Scan left to right. For each opener, push the closer we expect to see later.', A.chars('s', s), A.stack('expected closers', st));
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (CLOSE[c]) { st.push(CLOSE[c]); A.step(`'${c}' opens a bracket. Push its closer '${CLOSE[c]}'.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('expected closers', st)); continue; }
    if (!st.length || st[st.length - 1] !== c) { A.step(!st.length ? `'${c}' closes a bracket that was never opened. Invalid.` : `'${c}' arrives, but the top of the stack expects '${st[st.length - 1]}'. Invalid.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('expected closers', st), A.text('Result', 'false', 'bad')); return; }
    st.pop();
    A.step(`'${c}' matches the top of the stack. Pop it.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.stack('expected closers', st));
  }
  A.step(st.length ? `The string ended with ${st.length} unclosed bracket${st.length > 1 ? 's' : ''}. Invalid.` : 'The stack is empty, so every bracket was matched. Valid.', A.stack('expected closers', st), A.text('Result', String(!st.length), st.length ? 'bad' : 'ok'));
}
A.scenario('Nested', 's = "{[()]}"', () => run('{[()]}'));
A.scenario('Wrong order', 's = "([)]"', () => run('([)]'));
A.scenario('Edge: unclosed', 's = "(("', () => run('(('));
""",
        ),
    ],
)
