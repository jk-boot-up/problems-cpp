"""1614. Maximum Nesting Depth of the Parentheses"""

PROBLEM = dict(
    num=1614,
    slug='maximum-nesting-depth-of-the-parentheses',
    title='Maximum Nesting Depth of the Parentheses',
    diff='Easy',
    topic='String',
    spec=r"""
Return the largest number of nested parentheses in the valid expression `s`, which may also contain digits and `+ - * /`.

**Example**
```
"(1+(2*3)+((8)/4))+1" → 3
"()(())((()()))"      → 3
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static MaxNestingDepth solution;

TEST(examples) {
    expectEqual(3, solution.maxDepth("(1+(2*3)+((8)/4))+1"));
    expectEqual(3, solution.maxDepth("(1)+((2))+(((3)))"));
    expectEqual(3, solution.maxDepth("()(())((()()))"));
    expectEqual(0, solution.maxDepth("1+2"));
}
""",
    versions=[
        dict(
            name='Remove inner pairs in rounds',
            idea='Keep only brackets and delete all "()" again and again; the number of rounds is the depth.',
            approach=r"""
**Peeling.** Each round removes the innermost pairs. Deleting `()` once can make new pairs, but these belong to the next round.

* Time: **O(n²)** — up to n/2 rounds over the string.
* Space: **O(n)** — the string.
""",
            code=r"""
class MaxNestingDepth {
public:
    int maxDepth(std::string s) {
        std::erase_if(s, [](char c) { return c != '(' && c != ')'; });
        int rounds = 0;
        while (!s.empty()) {
            s = replaceAll(s, "()", "");  // removes every innermost pair at once
            ++rounds;
        }
        return rounds;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Start with the expression.', A.chars('s', s)); s = s.replace(/[^()]/g, ''); A.step('Keep only the brackets.', A.chars('brackets', s)); let r = 0; while (s) { let o = ''; const hl = {}; for (let i = 0; i < s.length; i++) { if (s.startsWith('()', i)) { hl[i] = hl[i + 1] = 'bad'; i++; } else o += s[i]; } r++; A.step(`Round ${r}: remove the marked pairs.`, A.chars('brackets', s, { hl }), A.vars({ rounds: r })); s = o; } A.step(`Nothing is left after ${r} rounds.`, A.text('Result', r, 'ok'));
}
A.scenario('An expression', '"(1+(2*3)+((8)/4))+1"', () => run('(1+(2*3)+((8)/4))+1'));
""",
        ),
        dict(
            name='Count open brackets',
            idea='The depth at each place is the number of open brackets; keep its maximum.',
            approach=r"""
**Counter.** `(` raises the depth, `)` lowers it, everything else is ignored.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaxNestingDepth {
public:
    int maxDepth(const std::string& s) {
        int depth = 0, best = 0;
        for (char c : s) {
            if (c == '(') best = std::max(best, ++depth);
            else if (c == ')') --depth;
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  let d = 0, b = 0; A.step('Follow the depth.', A.chars('s', s)); [...s].forEach((c, i) => { if (c === '(') b = Math.max(b, ++d); else if (c === ')') d--; else return; A.step(c === '(' ? `( opens: depth ${d}.` : `) closes: depth ${d}.`, A.chars('s', s, { hl: { [i]: c === '(' ? 'ok' : 'cur' } }), A.vars({ depth: d, best: b })); }); A.step(`Largest depth: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('An expression', '"(1+(2*3)+((8)/4))+1"', () => run('(1+(2*3)+((8)/4))+1'));
A.scenario('Brackets only', '"()(())"', () => run('()(())'));
""",
        ),
    ],
)
