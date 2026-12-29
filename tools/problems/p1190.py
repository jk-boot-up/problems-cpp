"""1190. Reverse Substrings Between Each Pair of Parentheses"""

PROBLEM = dict(
    num=1190,
    slug='reverse-substrings-between-each-pair-of-parentheses',
    title='Reverse Substrings Between Each Pair of Parentheses',
    diff='Medium',
    topic='Stack',
    spec=r"""
Reverse the text in each pair of matching brackets, from the innermost outwards, and return the result without brackets.

**Example**
```
"(abcd)"        → "dcba"
"(u(love)i)"    → "iloveu"
"(ed(et(oc))el)" → "leetcode"
```

**Constraints**
* `1 <= s.length <= 2000`, brackets are balanced
""",
    test=r"""
static ReverseParentheses solution;

TEST(examples) {
    expectEqual("dcba", solution.reverseParentheses("(abcd)"));
    expectEqual("iloveu", solution.reverseParentheses("(u(love)i)"));
    expectEqual("leetcode", solution.reverseParentheses("(ed(et(oc))el)"));
    expectEqual("abc", solution.reverseParentheses("abc"));
    expectEqual("abfedcg", solution.reverseParentheses("ab(cdef)g"));
}
""",
    versions=[
        dict(
            name='Reverse with a stack of positions',
            idea='At each closing bracket, reverse the part of the output that began at the matching opening one.',
            approach=r"""
**Simulate.** Remember the output length at every `(`. At `)`, reverse everything written since then.

* Time: **O(n²)** — deeply nested text is reversed again and again.
* Space: **O(n)** — output and stack.
""",
            code=r"""
class ReverseParentheses {
public:
    std::string reverseParentheses(const std::string& s) {
        std::string out;
        std::stack<int> starts;
        for (char c : s) {
            if (c == '(') {
                starts.push(std::ssize(out));
            } else if (c == ')') {
                std::reverse(out.begin() + starts.top(), out.end());
                starts.pop();
            } else {
                out += c;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let o = ''; const st = []; A.step('Write letters; reverse at each closing bracket.', A.chars('s', s)); [...s].forEach((c, i) => { let m; if (c === '(') { st.push(o.length); m = `Remember the output length ${o.length}.`; } else if (c === ')') { const f = st.pop(); o = o.slice(0, f) + [...o.slice(f)].reverse().join(''); m = `Reverse everything from ${f} on.`; } else { o += c; m = `Write '${c}'.`; } A.step(m, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('output', o || ' '), A.stack('starts', st)); }); A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Nested', '"(u(love)i)"', () => run('(u(love)i)'));
""",
        ),
        dict(
            name='Walk through the brackets',
            idea='Jump from each bracket to its partner and turn around: every letter is read once, in the final order.',
            approach=r"""
**Wormholes.** Reversing a bracketed part means reading it from the other end. Find the partner of every bracket with a stack. Then walk: at a bracket, jump to its partner and change direction; write every letter you pass.

* Time: **O(n)** — each position is visited a constant number of times.
* Space: **O(n)** — partners and stack.
""",
            code=r"""
class ReverseParentheses {
public:
    std::string reverseParentheses(const std::string& s) {
        int n = std::ssize(s);
        std::vector<int> partner(n);
        std::stack<int> open;
        for (int i = 0; i < n; ++i) {
            if (s[i] == '(') open.push(i);
            if (s[i] == ')') {
                partner[i] = open.top();
                open.pop();
                partner[partner[i]] = i;
            }
        }
        std::string out;
        for (int i = 0, step = 1; i < n; i += step) {
            if (std::isalpha(s[i])) out += s[i];
            else {
                i = partner[i];
                step = -step;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const p = {}, st = []; [...s].forEach((c, i) => { if (c === '(') st.push(i); if (c === ')') { const o = st.pop(); p[i] = o; p[o] = i; } }); A.step('Find the partner of every bracket.', A.chars('s', s), A.map('partner', p)); let o = ''; for (let i = 0, d = 1; i < s.length; i += d) { if (p[i] === undefined) { o += s[i]; A.step(`Write '${s[i]}', going ${d > 0 ? 'right' : 'left'}.`, A.chars('s', s, { hl: { [i]: 'ok' } }), A.text('result', o)); } else { const j = i; i = p[i]; d = -d; A.step(`Bracket at ${j}: jump to ${i} and turn ${d > 0 ? 'right' : 'left'}.`, A.chars('s', s, { hl: { [j]: 'cur', [i]: 'alt' } }), A.text('result', o)); } } A.step(`Result: "${o}".`, A.text('Result', o, 'ok'));
}
A.scenario('Nested', '"(u(love)i)"', () => run('(u(love)i)'));
A.scenario('Text outside', '"ab(cd)e"', () => run('ab(cd)e'));
""",
        ),
    ],
)
