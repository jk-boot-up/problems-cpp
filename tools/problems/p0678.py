"""678. Valid Parenthesis String"""

PROBLEM = dict(
    num=678,
    slug='valid-parenthesis-string',
    title='Valid Parenthesis String',
    diff='Medium',
    topic='Greedy',
    spec=r"""
`s` contains `(`, `)` and `*`, where `*` can be `(`, `)` or empty. Return `true` if some choice makes `s` a valid parentheses string.

**Example**
```
"()" → true,   "(*)" → true,   "(*))" → true,   ")(" → false
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static ValidParenthesisString solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.checkValidString(s)); }

TEST(checksTable) {
    checks("()", true);
    checks("(*)", true);
    checks("(*))", true);
    checks(")(", false);
    checks("((*", false);
    checks("*", true);
}
""",
    versions=[
        dict(
            name='All possible balances',
            idea='Store every number of open brackets that is possible after each character.',
            approach=r"""
**Set of states.** An opening bracket raises each possible balance by 1, a closing one lowers it, and a star allows both or no change. Negative balances are dropped. At the end, 0 must be possible.

* Time: **O(n²)** — up to `n` balances per character.
* Space: **O(n)** — the possible balances.
""",
            code=r"""
class ValidParenthesisString {
public:
    bool checkValidString(const std::string& s) {
        int n = std::ssize(s);
        std::vector<bool> possible(n + 2);
        possible[0] = true;
        for (char c : s) {
            std::vector<bool> next(n + 2);
            for (int open = 0; open <= n; ++open) {
                if (!possible[open]) continue;
                if (c != ')') next[open + 1] = true;
                if (c != '(' && open > 0) next[open - 1] = true;
                if (c == '*') next[open] = true;
            }
            possible = std::move(next);
        }
        return possible[0];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  let P = new Set([0]); const V = i => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('possible balances', [...P].sort((a, b) => a - b), { noIdx: true })]; A.step('At the start, nothing is open.', V(-1)); [...s].forEach((c, i) => { const N = new Set(); for (const o of P) { if (c !== ')') N.add(o + 1); if (c !== '(' && o) N.add(o - 1); if (c === '*') N.add(o); } P = N; A.step(c === '(' ? 'Every balance grows by 1.' : c === ')' ? `Every balance shrinks by 1${P.size ? '' : ': nothing is left'}.` : 'A star: one more, one less, or unchanged.', V(i)); }); const o = P.has(0); A.step(o ? '0 is possible: valid.' : '0 is not possible: not valid.', V(-1), A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Valid', '(*))', () => run('(*))'));
A.scenario('Not valid', '((*', () => run('((*'));
""",
        ),
        dict(
            name='Range of open counts',
            idea="Track the range [lo, hi] of possible open-bracket counts; '*' widens the range.",
            approach=r"""
**Interval of open counts.** `lo` is the fewest open brackets possible, `hi` the most. `(` raises both, `)` lowers both, `*` lowers `lo` and
raises `hi`. If `hi < 0`, too many `)` appear: fail. Clamp `lo` at 0. At the end, valid iff `lo == 0`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.
""",
            code=r"""
class ValidParenthesisString {
public:
    bool checkValidString(const std::string& s) {
        int lo = 0, hi = 0;
        for (char c : s) {
            if (c == '(') {
                ++lo;
                ++hi;
            } else if (c == ')') {
                --lo;
                --hi;
            } else {
                --lo;
                ++hi;
            }
            if (hi < 0) return false;
            lo = std::max(lo, 0);
        }
        return lo == 0;
    }
};
""",
            trace=r"""
function run(s) {
  let lo = 0, hi = 0;
  A.step('lo and hi bound how many brackets might still be open. A star can be "(", ")" or nothing, so it widens the range.', A.chars('s', s), A.vars({ lo, hi }));
  for (let i = 0; i < s.length; i++) {
    const c = s[i];
    if (c === '(') { lo++; hi++; } else if (c === ')') { lo--; hi--; } else { lo--; hi++; }
    if (hi < 0) { A.step(`Too many ')' even if every star were '(': invalid.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.vars({ lo, hi }), A.text('Result', 'false', 'bad')); return; }
    lo = Math.max(lo, 0);
    A.step(`'${c}': open count is now between ${lo} and ${hi}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.vars({ lo, hi }));
  }
  A.step(lo === 0 ? 'Zero open brackets is possible, so the string can be valid.' : `At least ${lo} brackets stay open: invalid.`, A.text('Result', String(lo === 0), lo === 0 ? 'ok' : 'bad'));
}
A.scenario('Valid', 's = "(*))"', () => run('(*))'));
A.scenario('Invalid', 's = "((*"', () => run('((*'));
""",
        ),
    ],
)
