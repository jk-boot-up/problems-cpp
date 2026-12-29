"""925. Long Pressed Name"""

PROBLEM = dict(
    num=925,
    slug='long-pressed-name',
    title='Long Pressed Name',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
While typing `name`, some keys may have been pressed too long, so that a character appears several times. Return whether `typed` can be the result.

**Example**
```
name = "alex", typed = "aaleex"   → true
name = "saeed", typed = "ssaaedd" → false
```

**Constraints**
* `1 <= name.length, typed.length <= 1000`
""",
    test=r"""
static LongPressedName solution;

TEST(examples) {
    expectTrue(solution.isLongPressedName("alex", "aaleex"));
    expectFalse(solution.isLongPressedName("saeed", "ssaaedd"));
    expectTrue(solution.isLongPressedName("aab", "aaabb"));
    expectFalse(solution.isLongPressedName("alex", "aaleexa"));
    expectFalse(solution.isLongPressedName("alexd", "ale"));
}
""",
    versions=[
        dict(
            name='Compare groups',
            idea='Write both texts as groups of equal characters and compare group by group.',
            approach=r"""
**Run lengths.** Both must have the same characters in the same order of groups, and each typed group must be at least as long.

* Time: **O(n + m)** — building and comparing the groups.
* Space: **O(n + m)** — the groups.
""",
            code=r"""
class LongPressedName {
public:
    bool isLongPressedName(const std::string& name, const std::string& typed) {
        std::vector<std::vector<int>> a = groups(name);
        std::vector<std::vector<int>> b = groups(typed);
        if (std::ssize(a) != std::ssize(b)) return false;
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i][0] != b[i][0] || a[i][1] > b[i][1]) return false;
        return true;
    }

private:
    std::vector<std::vector<int>> groups(const std::string& s) {
        std::vector<std::vector<int>> out;  // character, length
        for (char c : s) {
            if (out.empty() || out.back()[0] != c) out.push_back({c, 0});
            ++out.back()[1];
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, t) {
  const G = s => [...s.matchAll(/(.)\1*/g)].map(m => [m[1], m[0].length]), a = G(n), b = G(t), L = g => g.map(x => `${x[0]} × ${x[1]}`); A.step('Two texts.', A.chars('name', n), A.chars('typed', t)); A.step('Groups of equal characters.', A.arr('name', L(a)), A.arr('typed', L(b))); if (a.length !== b.length) A.step('The number of groups differs.', A.vars({ name: a.length, typed: b.length })); let o = a.length === b.length; for (let i = 0; o && i < a.length; i++) { o = a[i][0] === b[i][0] && a[i][1] <= b[i][1]; A.step(`Group ${i}: ${L(a)[i]} and ${L(b)[i]}${o ? ' fit' : ' do not fit'}.`, A.arr('name', L(a), { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('typed', L(b), { hl: { [i]: o ? 'ok' : 'bad' } })); } A.step(o ? 'All groups fit.' : 'Not possible.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('A character is missing', '"saeed"', () => run('saeed', 'ssaaedd'));
A.scenario('Keys held too long', '"alex"', () => run('alex', 'aaleex'));
""",
        ),
        dict(
            name='Match or repeat',
            idea='Each typed character is either the next one of the name or a repetition of the one before it.',
            approach=r"""
**Two pointers.** If the characters are equal, both move on. Otherwise the typed character must equal the previous typed one; it is skipped. In the end, the whole name must have been matched.

* Time: **O(n + m)** — one pass over both.
* Space: **O(1)**
""",
            code=r"""
class LongPressedName {
public:
    bool isLongPressedName(const std::string& name, const std::string& typed) {
        int i = 0;
        for (int j = 0; j < std::ssize(typed); ++j) {
            if (i < std::ssize(name) && name[i] == typed[j]) ++i;
            else if (j == 0 || typed[j] != typed[j - 1]) return false;
        }
        return i == std::ssize(name);
    }
};
""",
            trace=r"""
function run(n, t) {
  let i = 0; A.step('Follow the typed text.', A.chars('name', n), A.chars('typed', t)); for (let j = 0; j < t.length; j++) { const m = n[i] === t[j], r = !m && j > 0 && t[j] === t[j - 1]; A.step(m ? `${t[j]} is the next character of the name.` : r ? `${t[j]} repeats the character before it.` : `${t[j]} fits neither.`, A.chars('name', n, { hl: { ...Object.fromEntries([...Array(i).keys()].map(k => [k, 'sel'])), [i]: m ? 'ok' : r ? '' : 'bad' } }), A.chars('typed', t, { hl: { [j]: m ? 'ok' : r ? 'alt' : 'bad' } })); if (m) i++; else if (!r) { A.step('Not possible.', A.text('Result', false, 'bad')); return; } } const o = i === n.length; A.step(o ? 'The whole name was typed.' : `${n.slice(i)} is missing.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Keys held too long', '"alex"', () => run('alex', 'aaleex'));
A.scenario('A character is missing', '"saeed"', () => run('saeed', 'ssaaedd'));
""",
        ),
    ],
)
