"""1221. Split a String in Balanced Strings"""

PROBLEM = dict(
    num=1221,
    slug='split-a-string-in-balanced-strings',
    title='Split a String in Balanced Strings',
    diff='Easy',
    topic='Greedy',
    spec=r"""
The balanced string `s` has equally many `L` and `R`. Split it into as many balanced parts as possible and return their number.

**Example**
```
"RLRRLLRLRL" → 4   (RL, RRLL, RL, RL)
"RLRRRLLRLL" → 2   (RL, RRRLLRLL)
"LLLLRRRR"   → 1
```

**Constraints**
* `2 <= s.length <= 1000`
""",
    test=r"""
static BalancedSplit solution;

TEST(examples) {
    expectEqual(4, solution.balancedStringSplit("RLRRLLRLRL"));
    expectEqual(2, solution.balancedStringSplit("RLRRRLLRLL"));
    expectEqual(1, solution.balancedStringSplit("LLLLRRRR"));
}
""",
    versions=[
        dict(
            name='Stack of open letters',
            idea='Cancel each letter with an opposite one; an empty stack closes a part.',
            approach=r"""
**Like matching brackets.** If the top of the stack is the other letter, both disappear. Otherwise, push the letter. The stack only ever holds equal letters, so its size is the balance.

* Time: **O(n)** — each letter is pushed or cancels another one.
* Space: **O(n)** — the stack.
""",
            code=r"""
class BalancedSplit {
public:
    int balancedStringSplit(const std::string& s) {
        std::stack<char> open;
        int parts = 0;
        for (char c : s) {
            if (open.empty() || open.top() == c) open.push(c);
            else open.pop();
            if (open.empty()) ++parts;
        }
        return parts;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const S = []; let p = 0; A.step('Opposite letters cancel each other.', A.chars('s', s), A.stack('open', S)); [...s].forEach((c, i) => { const q = !S.length || S.at(-1) === c; if (q) S.push(c); else S.pop(); if (!S.length) p++; A.step(q ? `Push ${c}.` : `${c} cancels the top.${S.length ? '' : ' The stack is empty: a part ends.'}`, A.chars('s', s, { hl: { [i]: S.length ? 'cur' : 'ok' } }), A.stack('open', S), A.vars({ parts: p })); }); A.step(`${p} part${p > 1 ? 's' : ''}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two parts', '"RLRRRLLRLL"', () => run('RLRRRLLRLL'));
""",
        ),
        dict(
            name='Cut at every zero',
            idea='Whenever as many L as R were read, a part can be closed.',
            approach=r"""
**Cut as early as possible.** Count `L` as +1 and `R` as -1. Each time the balance is 0, a balanced part ends. Cutting there is never bad: the rest is balanced too.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BalancedSplit {
public:
    int balancedStringSplit(const std::string& s) {
        int balance = 0, parts = 0;
        for (char c : s) {
            balance += c == 'L' ? 1 : -1;
            if (balance == 0) ++parts;
        }
        return parts;
    }
};
""",
            trace=r"""
function run(s) {
  let b = 0, p = 0, f = 0; const h = {}; A.step('L counts +1, R counts −1.', A.chars('s', s)); [...s].forEach((c, i) => { b += c === 'L' ? 1 : -1; const z = b === 0, g = f; if (z) { p++; for (let j = f; j <= i; j++) h[j] = p % 2 ? 'ok' : 'alt'; f = i + 1; } A.step(z ? `${c}: balance 0, "${s.slice(g, i + 1)}" is a part.` : `${c}: balance ${b}.`, A.chars('s', s, { hl: { ...h, ...(z ? {} : { [i]: 'cur' }) } }), A.vars({ balance: b, parts: p })); }); A.step(`${p} part${p > 1 ? 's' : ''}.`, A.text('Result', p, 'ok'));
}
A.scenario('Four parts', '"RLRRLLRLRL"', () => run('RLRRLLRLRL'));
A.scenario('Cannot be split', '"LLLRRR"', () => run('LLLRRR'));
""",
        ),
    ],
)
