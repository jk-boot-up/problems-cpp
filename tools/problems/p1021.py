"""1021. Remove Outermost Parentheses"""

PROBLEM = dict(
    num=1021,
    slug='remove-outermost-parentheses',
    title='Remove Outermost Parentheses',
    diff='Easy',
    topic='Stack',
    spec=r"""
A valid parentheses string is a chain of primitive parts, which cannot be split any further. Remove the outer pair of each primitive part.

**Example**
```
"(()())(())" → "()()()"
"()()"       → ""
```

**Constraints**
* `1 <= s.length <= 10^5`, `s` is valid
""",
    test=r"""
static RemoveOuterParentheses solution;

TEST(examples) {
    expectEqual("()()()", solution.removeOuterParentheses("(()())(())"));
    expectEqual("()()()()(())", solution.removeOuterParentheses("(()())(())(()(()))"));
    expectEqual("", solution.removeOuterParentheses("()()"));
}
""",
    versions=[
        dict(
            name='Cut out primitive parts',
            idea='Find the end of each part and copy everything between its first and last bracket.',
            approach=r"""
**Balance zero.** A primitive part ends where the balance returns to 0. Take the substring without its first and last character and continue behind it.

* Time: **O(n)** — finding and copying each part.
* Space: **O(n)** — the result.
""",
            code=r"""
class RemoveOuterParentheses {
public:
    std::string removeOuterParentheses(const std::string& s) {
        std::string out;
        for (int from = 0, i = 0, balance = 0; i < std::ssize(s); ++i) {
            balance += s[i] == '(' ? 1 : -1;
            if (balance > 0) continue;
            out.append(s, from + 1, i - from - 1);
            from = i + 1;
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let b = 0, f = 0, o = ''; const B = []; let x = 0; for (const c of s) B.push(x += c === '(' ? 1 : -1); A.step('Compute the balance. Each 0 ends a part.', A.chars('s', s), A.arr('balance', B, { hl: Object.fromEntries(B.map((v, i) => [i, v ? '' : 'ok'])) })); B.forEach((v, i) => { if (v) return; A.step(`Positions ${f} to ${i} form a part.`, A.chars('s', s, { range: [f, i], hl: { [f]: 'bad', [i]: 'bad' } })); o += s.slice(f + 1, i); A.step(`Copy "${s.slice(f + 1, i)}".`, A.chars('s', s, { range: [f, i] }), A.vars({ result: o || '–' })); f = i + 1; }); A.step(`Result: "${o}".`, A.text('Result', o || '""', 'ok'));
}
A.scenario('Two parts', '"(()())(())"', () => run('(()())(())'));
""",
        ),
        dict(
            name='Depth counter',
            idea='A bracket is an outer one if it opens at depth 0 or closes back to depth 0.',
            approach=r"""
**Track the depth.** For `(`, copy it only if the depth before it is above 0. For `)`, lower the depth first and copy it only if the depth is still above 0.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class RemoveOuterParentheses {
public:
    std::string removeOuterParentheses(const std::string& s) {
        std::string out;
        int depth = 0;
        for (char c : s) {
            if (c == ')') --depth;
            if (depth > 0) out += c;
            if (c == '(') ++depth;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  let d = 0, o = ''; const k = {}; A.step('Copy only what lies inside another pair.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === ')') d--; const u = d > 0; if (u) o += c; k[i] = u ? 'ok' : 'bad'; A.step(u ? `${c} at depth ${d}: copy it.` : `${c} is an outer bracket: skip it.`, A.chars('s', s, { hl: k }), A.vars({ result: o || '–' })); if (c === '(') d++; }); A.step(`Result: "${o}".`, A.text('Result', o || '""', 'ok'));
}
A.scenario('Two parts', '"(()())(())"', () => run('(()())(())'));
A.scenario('Nothing remains', '"()()"', () => run('()()'));
""",
        ),
    ],
)
