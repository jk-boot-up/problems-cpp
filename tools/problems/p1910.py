"""1910. Remove All Occurrences of a Substring"""

PROBLEM = dict(
    num=1910,
    slug='remove-all-occurrences-of-a-substring',
    title='Remove All Occurrences of a Substring',
    diff='Medium',
    topic='Stack',
    spec=r"""
While `s` contains `part`, remove its leftmost occurrence. Return the result.

**Example**
```
s = "daabcbaabcbc", part = "abc" → "dab"
s = "axxxxyyyyb",   part = "xy"  → "ab"
```

**Constraints**
* `1 <= s.length, part.length <= 1000`
""",
    test=r"""
static RemoveOccurrences solution;

TEST(examples) {
    expectEqual("dab", solution.removeOccurrences("daabcbaabcbc", "abc"));
    expectEqual("ab", solution.removeOccurrences("axxxxyyyyb", "xy"));
    expectEqual("", solution.removeOccurrences("aaaa", "a"));
    expectEqual("ab", solution.removeOccurrences("ab", "abc"));
}
""",
    versions=[
        dict(
            name='Search and cut',
            idea='Find the leftmost occurrence again and again and delete it.',
            approach=r"""
**Follow the description.** `indexOf` finds the leftmost occurrence, `delete` removes it. Stop when none is left.

* Time: **O(n² / m)** — up to n / m removals, each with a search and a shift; in the worst case the search compares O(n · m) characters.
* Space: **O(n)** — the changing string.
""",
            code=r"""
class RemoveOccurrences {
public:
    std::string removeOccurrences(const std::string& s, const std::string& part) {
        std::string text = s;
        for (int i = static_cast<int>(text.find(part)); i >= 0; i = static_cast<int>(text.find(part)))
            text.erase(i, std::ssize(part));
        return text;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, p) {
  A.step(`Look for "${p}".`, A.chars('s', s)); for (let i; (i = s.indexOf(p)) >= 0;) { A.step(`Leftmost occurrence at ${i}.`, A.chars('s', s, { hl: Object.fromEntries([...p].map((_, j) => [i + j, 'bad'])) })); s = s.slice(0, i) + s.slice(i + p.length); A.step('Remove it and search again from the start.', A.chars('s', s)); }
  A.step(`No occurrence is left: "${s}".`, A.text('Result', s, 'ok'));
}
A.scenario('Removals join new pieces', '"axxxyyyb", part "xy"', () => run('axxxyyyb', 'xy'));
""",
        ),
        dict(
            name='KMP state on a stack',
            idea='Keep the matched length for every character kept; after a removal, matching continues where it was before.',
            approach=r"""
**Matching that can be undone.** Append characters to a result and store after each one how much of `part` is matched there (as in KMP). When the whole `part` is matched, cut it off; the stored value at the new end tells exactly how much is matched now, so nothing is read twice.

* Time: **O(n + m)** — KMP over the text, plus the failure table.
* Space: **O(n + m)** — result, stored states and table.
""",
            code=r"""
class RemoveOccurrences {
public:
    std::string removeOccurrences(const std::string& s, const std::string& part) {
        int m = std::ssize(part);
        std::vector<int> fail(m);
        std::vector<int> matched(s.size() + 1);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && part[i] != part[k]) k = fail[k - 1];
            if (part[i] == part[k]) ++k;
            fail[i] = k;
        }
        std::string out;
        for (char c : s) {
            int k = matched[std::ssize(out)];
            while (k > 0 && c != part[k]) k = fail[k - 1];
            if (c == part[k]) ++k;
            out += c;
            if (k == m) out.resize(std::ssize(out) - m);
            else matched[std::ssize(out)] = k;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s, p) {
  const f = [0]; for (let i = 1, k = 0; i < p.length; i++) { while (k && p[i] !== p[k]) k = f[k - 1]; if (p[i] === p[k]) k++; f[i] = k; } let o = [], M = [0]; A.step(`Build the result and note how much of "${p}" is matched at its end.`, A.chars('s', s));
  [...s].forEach((c, i) => { let k = M.at(-1); while (k && c !== p[k]) k = f[k - 1]; if (c === p[k]) k++; o.push(c); M.push(k); const full = k === p.length; const V = hl => [A.chars('s', s, { hl: { [i]: 'cur' } }), A.arr('result', o, { hl }), A.arr('matched', M.slice(1), { noIdx: true })]; A.step(full ? `'${c}' completes "${p}": remove it.` : `'${c}': ${k} matched.`, V(full ? Object.fromEntries(p.split('').map((_, j) => [o.length - 1 - j, 'bad'])) : { [o.length - 1]: k ? 'ok' : 'cur' })); if (full) { o = o.slice(0, -p.length); M = M.slice(0, -p.length); } });
  A.step(`Result: "${o.join('')}".`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Removals join new pieces', '"axxxyyyb", part "xy"', () => run('axxxyyyb', 'xy'));
A.scenario('LeetCode example', '"daabcbaabcbc", part "abc"', () => run('daabcbaabcbc', 'abc'));
""",
        ),
    ],
)
