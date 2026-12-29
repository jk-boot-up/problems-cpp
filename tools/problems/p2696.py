"""2696. Minimum String Length After Removing Substrings"""

PROBLEM = dict(
    num=2696,
    slug='minimum-string-length-after-removing-substrings',
    title='Minimum String Length After Removing Substrings',
    diff='Easy',
    topic='Stack',
    spec=r"""
In one operation, remove any occurrence of `"AB"` or `"CD"` from the string; the rest is joined again. Return the smallest possible length.

**Example**
```
"ABFCACDB" → 2
"ACBBD"    → 5
```

**Constraints**
* up to `100` uppercase letters
""",
    test=r"""
static MinimumLengthAfterRemoval solution;

TEST(examples) {
    expectEqual(2, solution.minLength("ABFCACDB"));
    expectEqual(5, solution.minLength("ACBBD"));
    expectEqual(0, solution.minLength("ACDB"));
}
""",
    versions=[
        dict(
            name='Replace again and again',
            idea='Remove all visible pairs until the string does not change.',
            approach=r"""
**Simulation.** Each round of `replace` can create new pairs, so repeat it.

* Time: **O(n²)** — up to `n / 2` rounds with one pass each.
* Space: **O(n)** — the new strings.
""",
            code=r"""
class MinimumLengthAfterRemoval {
public:
    int minLength(std::string s) {
        while (s.find("AB") != std::string::npos || s.find("CD") != std::string::npos)
            s = replaceAll(replaceAll(s, "AB", ""), "CD", "");
        return std::ssize(s);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const V = (w, p) => { const h = {}; for (let i = 0; i + 1 < w.length; i++) if (w.slice(i, i + 2) === p) h[i] = h[i + 1] = 'bad'; return A.chars('s', w || ' ', { hl: h }); }; A.step('Remove visible pairs.', V(s)); let r = 0; do { r++; for (const p of ['AB', 'CD']) { const n = s.split(p).length - 1; A.step(n ? `${p} occurs ${n} time${n > 1 ? 's' : ''}: remove ${n > 1 ? 'them' : 'it'}.` : `${p} does not occur.`, V(s, p), A.vars({ round: r, length: s.length })); s = s.replaceAll(p, ''); } } while (/AB|CD/.test(s)); A.step('No pair is left.', V(s), A.vars({ length: s.length })); A.step(`${s.length} letter${s.length === 1 ? '' : 's'} left.`, A.text('Result', s.length, 'ok'));
}
A.scenario('Pairs inside pairs', '"ABFCACDB"', () => run('ABFCACDB'));
""",
        ),
        dict(
            name='Stack',
            idea='A closing letter removes the fitting letter on top of the stack.',
            approach=r"""
**Like brackets.** `A` and `B` behave like an opening and a closing bracket, and so do `C` and `D`. Put each letter on the stack, except if it forms a pair with the top: then remove the top. New pairs after joining are found automatically.

* Time: **O(n)** — each letter is pushed and popped at most once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MinimumLengthAfterRemoval {
public:
    int minLength(const std::string& s) {
        std::stack<char> stack;
        for (char c : s) {
            bool pair = !stack.empty() && ((c == 'B' && stack.top() == 'A') || (c == 'D' && stack.top() == 'C'));
            if (pair) stack.pop();
            else stack.push(c);
        }
        return std::ssize(stack);
    }
};
""",
            trace=r"""
function run(s) {
  const K = []; A.step('The stack is empty.', A.chars('s', s), A.stack('stack', K)); [...s].forEach((c, i) => { const t = K.at(-1), p = (c === 'B' && t === 'A') || (c === 'D' && t === 'C'); if (p) K.pop(); else K.push(c); A.step(p ? `${t}${c} is a pair: remove ${t}.` : `Push ${c}.`, A.chars('s', s, { hl: { [i]: p ? 'ok' : 'cur' } }), A.stack('stack', K)); }); A.step(`${K.length} letter${K.length === 1 ? '' : 's'} left${K.length ? `: ${K.join('')}` : ''}.`, A.text('Result', K.length, 'ok'));
}
A.scenario('Pairs inside pairs', '"ABFCACDB"', () => run('ABFCACDB'));
A.scenario('Nothing to remove', '"ACBBD"', () => run('ACBBD'));
""",
        ),
    ],
)
