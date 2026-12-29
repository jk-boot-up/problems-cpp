"""32. Longest Valid Parentheses"""

PROBLEM = dict(
    num=32,
    slug='longest-valid-parentheses',
    title='Longest Valid Parentheses',
    diff='Hard',
    topic='Stack',
    spec=r"""
Given a string of `'('` and `')'`, return the length of the longest **well-formed** (valid) parentheses substring.

**Example**
```
"(()" → 2,   ")()())" → 4,   "" → 0
```

**Constraints**
* `0 <= s.length <= 3 * 10^4`
""",
    test=r"""
static LongestValidParentheses solution;

static void lengths(const std::string& s, int expected) { expectEqual(expected, solution.longestValidParentheses(s)); }

TEST(lengthsTable) {
    lengths("(()", 2);
    lengths(")()())", 4);
    lengths("", 0);
    lengths("()(()", 2);
    lengths("()(())", 6);
}
""",
    versions=[
        dict(
            name='Index stack with sentinel',
            idea="Keep a stack of indices with a sentinel for the last unmatched ')'; each match measures a valid stretch.",
            approach=r"""
**Index stack.** Push `-1` as a base. Push the index of each `'('`. For `')'`, pop: if the stack becomes empty this `')'` is unmatched, so
push its index as the new base; otherwise the valid stretch ends here and starts after the index now on top: `i - top`.

* Time: **O(n)** — each index is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class LongestValidParentheses {
public:
    int longestValidParentheses(const std::string& s) {
        std::stack<int> stack;
        stack.push(-1);
        int best = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '(') {
                stack.push(i);
            } else {
                stack.pop();
                if (stack.empty()) stack.push(i);
                else best = std::max(best, i - stack.top());
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  const st = [-1]; let best = 0, bs = 0;
  A.step('The stack holds indices of unmatched "(" above a base index: the position just before the current valid stretch.', A.chars('s', s), A.stack('stack (indices)', st));
  for (let i = 0; i < s.length; i++) {
    if (s[i] === '(') { st.push(i); A.step(`'(' at ${i}: push it.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('stack (indices)', st)); continue; }
    st.pop();
    if (!st.length) { st.push(i); A.step(`')' at ${i} has no partner. It becomes the new base.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.stack('stack (indices)', st)); }
    else { const len = i - st[st.length - 1]; if (len > best) { best = len; bs = st[st.length - 1] + 1; } A.step(`')' at ${i} closes a pair. The valid stretch runs from ${st[st.length - 1] + 1} to ${i}: length ${len}.`, A.chars('s', s, { range: [st[st.length - 1] + 1, i], hl: { [i]: 'ok' } }), A.stack('stack (indices)', st), A.vars({ best })); }
  }
  A.step(`The longest valid substring has length ${best}.`, A.chars('s', s, best ? { hl: Object.fromEntries([...Array(best).keys()].map(t => [bs + t, 'ok'])) } : {}), A.text('Result', best, 'ok'));
}
A.scenario('Classic', 's = ")()())"', () => run(')()())'));
A.scenario('Nested', 's = "()(())"', () => run('()(())'));
""",
        ),
        dict(
            name='Two passes with counters',
            idea='Count opening and closing brackets from the left, then from the right.',
            approach=r"""
**Without a stack.** Going from left to right, equal counts mean a valid part. If there are more closing ones, begin again. This misses parts where opening brackets are left over, such as `(()`. The second pass from right to left, with swapped roles, finds exactly these.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two counters.
""",
            code=r"""
class LongestValidParentheses {
public:
    int longestValidParentheses(const std::string& s) {
        return std::max(scan(s, 0, 1), scan(s, static_cast<int>(s.size()) - 1, -1));
    }

private:
    int scan(const std::string& s, int from, int step) {
        int open = 0, close = 0, best = 0;
        for (int i = from; i >= 0 && i < std::ssize(s); i += step) {
            if (s[i] == '(') ++open;
            else ++close;
            if (open == close) best = std::max(best, 2 * open);
            if (step * (close - open) > 0) open = close = 0;
        }
        return best;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  let b = 0; A.step('First from left to right.', A.chars('s', s)); for (const d of [1, -1]) { let o = 0, c = 0, st = d > 0 ? 0 : s.length - 1; for (let i = st; i >= 0 && i < s.length; i += d) { if (s[i] === '(') o++; else c++; const e = o === c, x = d * (c - o) > 0; if (e) b = Math.max(b, 2 * o); A.step(`${d > 0 ? 'To the right' : 'To the left'}, ${i}: ${o} open, ${c} closed${e ? `, a valid part of length ${2 * o}` : x ? ', this cannot become valid: begin again' : ''}.`, A.chars('s', s, { range: [Math.min(st, i), Math.max(st, i)], hl: { [i]: e ? 'ok' : x ? 'bad' : 'cur' } }), A.vars({ open: o, close: c, best: b })); if (x) { o = c = 0; st = i + d; } } } A.step(`Longest valid part: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Bracket too many at the start', ')()())', () => run(')()())'));
A.scenario('Only the second pass finds it', '(()', () => run('(()'));
""",
        ),
    ],
)
