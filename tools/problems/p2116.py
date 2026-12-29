"""2116. Check if a Parentheses String Can Be Valid"""

PROBLEM = dict(
    num=2116,
    slug='check-if-a-parentheses-string-can-be-valid',
    title='Check if a Parentheses String Can Be Valid',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`locked[i] = '1'` means that `s[i]` is fixed; the other brackets may be changed freely. Return whether `s` can become a valid parentheses string.

**Example**
```
s = "))()))", locked = "010100" → true
s = "()()", locked = "0000"     → true
s = ")", locked = "0"           → false
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static ParenthesesCanBeValid solution;

TEST(examples) {
    expectTrue(solution.canBeValid("))()))", "010100"));
    expectTrue(solution.canBeValid("()()", "0000"));
    expectFalse(solution.canBeValid(")", "0"));
    expectTrue(solution.canBeValid("(((())(((())", "111111010111"));
    expectFalse(solution.canBeValid("))", "11"));
    expectFalse(solution.canBeValid("((", "11"));
}
""",
    versions=[
        dict(
            name='Two stacks',
            idea='Keep the positions of fixed opening and of free brackets and match them.',
            approach=r"""
**Matching.** A fixed `)` is matched with a fixed `(` first, otherwise with a free position before it. At the end, each remaining fixed `(` needs a free position behind it. Free positions that are left pair up among themselves, because the length is even.

* Time: **O(n)** — each position is pushed and popped once.
* Space: **O(n)** — the stacks.
""",
            code=r"""
class ParenthesesCanBeValid {
public:
    bool canBeValid(const std::string& s, const std::string& locked) {
        if (std::ssize(s) % 2 == 1) return false;
        std::stack<int> open;
        std::stack<int> free;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (locked[i] == '0') free.push(i);
            else if (s[i] == '(') open.push(i);
            else if (!open.empty()) open.pop();
            else if (!free.empty()) free.pop();
            else return false;
        }
        while (!open.empty() && !free.empty() && open.top() < free.top()) {
            open.pop();
            free.pop();
        }
        return open.empty();
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, k) {
  const M = [...s].map((c, i) => (k[i] === '1' ? c : '?')), o = [], f = []; const V = h => [A.chars('fixed or free', M, { hl: h }), A.stack('fixed (', o), A.stack('free', f)]; A.step('Match the closing brackets with positions before them.', V({})); for (let i = 0; i < s.length; i++) { let t; if (M[i] === '?') { f.push(i); t = 'free: push its position'; } else if (M[i] === '(') { o.push(i); t = 'push its position'; } else if (o.length) t = `match with the ( at ${o.pop()}`; else if (f.length) t = `match with the free position ${f.pop()}`; else { A.step(`Position ${i}, ): nothing is left to match.`, V({ [i]: 'bad' })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } A.step(`Position ${i}, ${M[i]}: ${t}.`, V({ [i]: 'cur' })); } while (o.length && f.length && o.at(-1) < f.at(-1)) { const a = o.pop(), b = f.pop(); A.step(`The ( at ${a} is closed by the free position ${b}.`, V({ [a]: 'ok', [b]: 'ok' })); } const r = !o.length; A.step(r ? 'Everything is matched; free positions form pairs.' : 'An opening bracket stays open.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Possible', '"))()))"', () => run('))()))', '010100'));
A.scenario('Bracket stays open', '"()(("', () => run('()((', '0111'));
""",
        ),
        dict(
            name='Range of possible balances',
            idea='A free position can go up or down, so keep the smallest and largest possible number of open brackets.',
            approach=r"""
**Two bounds.** The length must be even. For a fixed bracket, both bounds change by the same step; for a free one, the lower bound falls and the upper one rises. If the upper bound gets negative, there are too many closing brackets. A negative lower bound is raised by 2 instead of to 0, since all possible balances have the same parity. In the end, 0 must be possible.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ParenthesesCanBeValid {
public:
    bool canBeValid(const std::string& s, const std::string& locked) {
        if (std::ssize(s) % 2 == 1) return false;
        int low = 0, high = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            bool free = locked[i] == '0', open = s[i] == '(';
            low += open && !free ? 1 : -1;
            high += open || free ? 1 : -1;
            if (high < 0) return false;
            if (low < 0) low += 2;
        }
        return low == 0;
    }
};
""",
            trace=r"""
function run(s, k) {
  let l = 0, h = 0; const M = [...s].map((c, i) => (k[i] === '1' ? c : '?')); A.step('A question mark may become ( or ).', A.chars('s', s), A.chars('fixed or free', M)); if (s.length % 2) { A.step('The length is odd.', A.vars({ length: s.length })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } for (let i = 0; i < s.length; i++) { const c = M[i]; l += c === '(' ? 1 : -1; h += c === ')' ? -1 : 1; if (h < 0) { A.step(`${c}: even the largest balance is negative.`, A.chars('fixed or free', M, { hl: { [i]: 'bad' } }), A.vars({ low: l, high: h })); A.step('Impossible.', A.text('Result', false, 'bad')); return; } const f = l < 0; if (f) l += 2; A.step(`${c === '?' ? 'Free: the balance can go down or up' : c === '(' ? 'Fixed (: both rise' : 'Fixed ): both fall'}. Between ${l} and ${h}${f ? ' (never below 0)' : ''}.`, A.chars('fixed or free', M, { hl: { [i]: 'cur' } }), A.vars({ low: l, high: h })); } const o = l === 0; A.step(o ? 'Balance 0 is possible at the end.' : `At least ${l} brackets stay open.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Possible', '"))()))"', () => run('))()))', '010100'));
A.scenario('Too many closing brackets', '"())(()"', () => run('())(()', '011011'));
""",
        ),
    ],
)
