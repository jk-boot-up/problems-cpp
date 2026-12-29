"""1541. Minimum Insertions to Balance a Parentheses String"""

PROBLEM = dict(
    num=1541,
    slug='minimum-insertions-to-balance-a-parentheses-string',
    title='Minimum Insertions to Balance a Parentheses String',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Each `(` must be closed by two consecutive `))`. Return the smallest number of brackets that must be inserted to make `s` balanced.

**Example**
```
"(()))"  → 1
"())"    → 0
"))())(" → 3
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static BalanceDoubleParentheses solution;

TEST(examples) {
    expectEqual(1, solution.minInsertions("(()))"));
    expectEqual(0, solution.minInsertions("())"));
    expectEqual(3, solution.minInsertions("))())("));
    expectEqual(5, solution.minInsertions(")))))))"));
}
""",
    versions=[
        dict(
            name='Stack of open brackets',
            idea='Look at closing brackets in pairs and match them with a stack.',
            approach=r"""
**Matching.** For a `)`, check whether the next character is one too. If not, one must be inserted. Then the pair needs an open bracket from the stack; if it is empty, insert one. At the end, each remaining `(` needs two closing brackets.

* Time: **O(n)** — each character once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class BalanceDoubleParentheses {
public:
    int minInsertions(const std::string& s) {
        std::stack<char> open;
        int inserted = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (s[i] == '(') {
                open.push('(');
                continue;
            }
            if (i + 1 < std::ssize(s) && s[i + 1] == ')') ++i;
            else ++inserted;
            if (open.empty()) ++inserted;
            else open.pop();
        }
        return inserted + 2 * std::ssize(open);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const O = []; let n = 0; A.step('Closing brackets are read in pairs.', A.chars('s', s), A.stack('open', O)); for (let i = 0; i < s.length; i++) { const k = i; if (s[i] === '(') { O.push('('); A.step('Push (.', A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('open', O), A.vars({ inserted: n })); continue; } const T = []; if (s[i + 1] === ')') { i++; T.push('A complete pair'); } else { n++; T.push('A single ), insert the second one'); } if (O.length) { O.pop(); T.push('it closes the top'); } else { n++; T.push('nothing is open, insert ('); } A.step(`${T.join('; ')}.`, A.chars('s', s, { hl: { [k]: 'cur', [i]: 'cur' } }), A.stack('open', O), A.vars({ inserted: n })); } n += 2 * O.length; A.step(`${O.length} open bracket${O.length === 1 ? ' is' : 's are'} left, each needs two.`, A.stack('open', O), A.vars({ inserted: n })); A.step(`${n} insertion${n === 1 ? '' : 's'}.`, A.text('Result', n, 'ok'));
}
A.scenario('Missing at both ends', '"))())("', () => run('))())('));
""",
        ),
        dict(
            name='Count the missing brackets',
            idea='Keep track of how many closing brackets are still needed.',
            approach=r"""
**Demand of closing brackets.** Each `(` adds 2 to `needed`. If `needed` is odd at this moment, a pair `))` was interrupted: insert one `)` first. Each `)` reduces the demand by 1. If it becomes -1, there was no opening bracket: insert `(`, then one more `)` is needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BalanceDoubleParentheses {
public:
    int minInsertions(const std::string& s) {
        int inserted = 0, needed = 0;
        for (char c : s) {
            if (c == '(') {
                if (needed % 2 == 1) {
                    ++inserted;
                    --needed;
                }
                needed += 2;
            } else if (--needed < 0) {
                ++inserted;
                needed = 1;
            }
        }
        return inserted + needed;
    }
};
""",
            trace=r"""
function run(s) {
  let i = 0, n = 0; A.step('Each ( needs two closing brackets.', A.chars('s', s)); [...s].forEach((c, k) => { let t; const b = i; if (c === '(') { const o = n % 2; if (o) { i++; n--; } n += 2; t = o ? 'a pair was interrupted, insert ) first; then two more are needed' : 'two more closing brackets are needed'; } else if (--n < 0) { i++; n = 1; t = 'nothing is open, insert ( before it; one more ) is needed'; } else t = 'one less is needed'; A.step(`${c}: ${t}.`, A.chars('s', s, { hl: { [k]: i > b ? 'bad' : 'ok' } }), A.vars({ inserted: i, needed: n })); }); A.step(n ? `Append ${n} missing closing bracket${n > 1 ? 's' : ''}.` : 'Nothing is open at the end.', A.vars({ inserted: i, needed: n })); A.step(`${i + n} insertion${i + n === 1 ? '' : 's'}.`, A.text('Result', i + n, 'ok'));
}
A.scenario('Missing at both ends', '"))())("', () => run('))())('));
A.scenario('One closing bracket is missing', '"(()))"', () => run('(()))'));
""",
        ),
    ],
)
