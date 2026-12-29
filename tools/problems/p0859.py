"""859. Buddy Strings"""

PROBLEM = dict(
    num=859,
    slug='buddy-strings',
    title='Buddy Strings',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return whether swapping exactly two letters (at different indices) of `s` gives `goal`.

**Example**
```
"ab", "ba" → true
"ab", "ab" → false
"aa", "aa" → true
```

**Constraints**
* up to `2 * 10^4` lowercase letters
""",
    test=r"""
static BuddyStrings solution;

TEST(examples) {
    expectTrue(solution.buddyStrings("ab", "ba"));
    expectFalse(solution.buddyStrings("ab", "ab"));
    expectTrue(solution.buddyStrings("aa", "aa"));
    expectFalse(solution.buddyStrings("abc", "abd"));
    expectFalse(solution.buddyStrings("abcd", "badc"));
    expectFalse(solution.buddyStrings("a", "ab"));
}
""",
    versions=[
        dict(
            name='Try every swap',
            idea='Swap each pair of indices and compare.',
            approach=r"""
**Brute force.** Follows the definition exactly; only for short strings.

* Time: **O(n³)** — `n²` swaps with one comparison of length `n` each.
* Space: **O(n)** — the characters.
""",
            code=r"""
class BuddyStrings {
public:
    bool buddyStrings(const std::string& s, const std::string& goal) {
        std::string a = s;
        std::string g = goal;
        for (int i = 0; i < std::ssize(a); ++i) {
            for (int j = i + 1; j < std::ssize(a); ++j) {
                swap(a, i, j);
                if (a == g) return true;
                swap(a, i, j);
            }
        }
        return false;
    }

private:
    void swap(std::string& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(s, g) {
  const a = [...s]; A.step('Try every swap.', A.chars('s', s), A.chars('goal', g)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { [a[i], a[j]] = [a[j], a[i]]; const o = a.join('') === g; A.step(`Swap ${i} and ${j}: ${a.join('')}${o ? ' is the goal' : ''}.`, A.chars('swapped', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.chars('goal', g)); if (o) { A.step('One swap is enough.', A.text('Result', true, 'ok')); return; } [a[i], a[j]] = [a[j], a[i]]; } A.step('No swap works.', A.text('Result', false, 'bad'));
}
A.scenario('Two crossed differences', '"abcde"', () => run('abcde', 'adcbe'));
""",
        ),
        dict(
            name='Look at the differences',
            idea='Either exactly two places differ crosswise, or the strings are equal and some letter occurs twice.',
            approach=r"""
**Two cases.** Equal strings: the swap must not change anything, so two equal letters are needed. Otherwise: remember the first differing index; at the second one, the letters must be crossed; there must be no third.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 26 marks.
""",
            code=r"""
class BuddyStrings {
public:
    bool buddyStrings(const std::string& s, const std::string& goal) {
        if (std::ssize(s) != std::ssize(goal)) return false;
        int first = -1, different = 0, seen = 0;
        bool twice = false;
        for (int i = 0; i < std::ssize(s); ++i) {
            int bit = 1 << (s[i] - 'a');
            twice |= (seen & bit) != 0;
            seen |= bit;
            if (s[i] == goal[i]) continue;
            if (++different == 1) first = i;
            else if (different > 2 || s[i] != goal[first] || s[first] != goal[i]) return false;
        }
        return different == 2 || (different == 0 && twice);
    }
};
""",
            trace=r"""
function run(s, g) {
  const D = [], H = {}; A.step('Compare both strings.', A.chars('s', s), A.chars('goal', g)); for (let i = 0; i < s.length; i++) { const e = s[i] === g[i]; if (!e) D.push(i); H[i] = e ? 'sel' : 'cur'; A.step(e ? `Index ${i}: equal.` : `Index ${i}: ${s[i]} and ${g[i]} differ.`, A.chars('s', s, { hl: H }), A.chars('goal', g, { hl: H }), A.vars({ differences: D.length })); if (D.length > 2) break; } const t = new Set(s).size < s.length; let o, m; if (!D.length) { o = t; m = t ? 'Equal strings with a repeated letter: swap the two equal ones.' : 'Equal strings without a repeated letter: every swap changes something.'; } else if (D.length === 2) { o = s[D[0]] === g[D[1]] && s[D[1]] === g[D[0]]; m = o ? 'The two differences are crossed: one swap solves them.' : 'The two differences are not crossed.'; } else { o = false; m = `${D.length === 1 ? 'One difference' : 'More than two differences'}: one swap cannot solve this.`; } A.step(m, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Two crossed differences', '"abcde"', () => run('abcde', 'adcbe'));
A.scenario('Equal with a repeated letter', '"abca"', () => run('abca', 'abca'));
A.scenario('Too many differences', '"abcd"', () => run('abcd', 'badc'));
""",
        ),
    ],
)
