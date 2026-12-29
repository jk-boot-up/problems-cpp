"""22. Generate Parentheses"""

PROBLEM = dict(
    num=22,
    slug='generate-parentheses',
    title='Generate Parentheses',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given `n` pairs of parentheses, generate all combinations of **well-formed** parentheses.

**Example**
```
Input:  n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```

**Constraints**
* `1 <= n <= 8`
""",
    test=r"""
static GenerateParentheses solution;

TEST(three) { expectEqual({"((()))", "(()())", "(())()", "()(())", "()()()"}, solution.generateParenthesis(3)); }

TEST(one) { expectEqual({"()"}, solution.generateParenthesis(1)); }

TEST(catalanCount) { expectEqual(1430, std::ssize(solution.generateParenthesis(8))); }
""",
    versions=[
        dict(
            name='Generate everything and test',
            idea='Build all strings of 2n brackets and keep the balanced ones.',
            approach=r"""
**Brute force.** At each place, try both brackets. Only complete strings are tested: the balance must never be negative and must end at 0. Almost all strings fail.

* Time: **O(4ⁿ · n)** — all strings of length `2n`, each tested once.
* Space: **O(n)** — the current string, besides the result.
""",
            code=r"""
class GenerateParentheses {
public:
    std::vector<std::string> generateParenthesis(int n) {
        std::vector<std::string> out;
        std::string text(2 * n, '\0');
        build(text, 0, out);
        return out;
    }

private:
    void build(std::string& text, int i, std::vector<std::string>& out) {
        if (i == std::ssize(text)) {
            if (balanced(text)) out.push_back(text);
            return;
        }
        for (char c : std::string{'(', ')'}) {
            text[i] = c;
            build(text, i + 1, out);
        }
    }

    bool balanced(const std::string& text) {
        int open = 0;
        for (char c : text) {
            open += c == '(' ? 1 : -1;
            if (open < 0) return false;
        }
        return open == 0;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  const O = []; let t = 0; A.step(`All strings with ${2 * n} brackets.`, A.vars({ strings: 4 ** n })); for (let m = 0; m < 4 ** n; m++) { const s = [...Array(2 * n).keys()].map(i => ((m >> (2 * n - 1 - i)) & 1 ? ')' : '(')).join(''); let b = 0, k = -1; for (let i = 0; i < s.length && k < 0; i++) { b += s[i] === '(' ? 1 : -1; if (b < 0) k = i; } const o = k < 0 && !b; t++; if (o) O.push(s); A.step(`${s}: ${o ? 'balanced' : k >= 0 ? `bracket ${k} closes nothing` : `${b} not closed`}.`, A.chars('text', s, { hl: o ? Object.fromEntries([...s].map((_, i) => [i, 'ok'])) : k >= 0 ? { [k]: 'bad' } : {} }), A.arr('found', O, { noIdx: true }), A.vars({ tested: t })); } A.step(`${O.length} strings are balanced.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two pairs', 'n = 2', () => run(2));
""",
        ),
        dict(
            name='Backtracking with open/close counts',
            idea="Add '(' while some remain, and ')' only when it would close an open one.",
            approach=r"""
**Track open and close counts.** Append `(` if `open < n`; append `)` if `close < open`. A string of length `2n` built this way is
always valid, and every valid string is reached exactly once.

* Time: **O(4ⁿ / √n)** — the number of valid strings (the Catalan number), each of length 2n.
* Space: **O(n)** — the recursion depth.
""",
            code=r"""
class GenerateParentheses {
public:
    std::vector<std::string> generateParenthesis(int n) {
        std::vector<std::string> out;
        std::string sb;
        backtrack(n, 0, 0, sb, out);
        return out;
    }

private:
    void backtrack(int n, int open, int close, std::string& sb, std::vector<std::string>& out) {
        if (std::ssize(sb) == 2 * n) {
            out.push_back(sb);
            return;
        }
        if (open < n) {
            sb += '(';
            backtrack(n, open + 1, close, sb, out);
            sb.pop_back();
        }
        if (close < open) {
            sb += ')';
            backtrack(n, open, close + 1, sb, out);
            sb.pop_back();
        }
    }
};
""",
            trace=r"""
function run(n) {
  const out = []; let s = '';
  A.step(`Build strings of length ${2 * n}. Add '(' while fewer than ${n} are open; add ')' only when it closes an open one.`, A.vars({ open: 0, close: 0 }), A.arr('results', out));
  (function bt(open, close) {
    if (s.length === 2 * n) { out.push(s); A.step(`"${s}" is complete and well formed.`, A.chars('current', s), A.arr('results', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    if (open < n) { s += '('; A.step(`Add '(' (${open + 1} opened).`, A.chars('current', s, { hl: { [s.length - 1]: 'cur' } }), A.vars({ open: open + 1, close })); bt(open + 1, close); s = s.slice(0, -1); }
    if (close < open) { s += ')'; A.step(`Add ')' to close one.`, A.chars('current', s, { hl: { [s.length - 1]: 'alt' } }), A.vars({ open, close: close + 1 })); bt(open, close + 1); s = s.slice(0, -1); }
  })(0, 0);
  A.step(`${out.length} well-formed strings.`, A.arr('results', out));
}
A.scenario('n = 3', 'five results', () => run(3));
""",
        ),
    ],
)
