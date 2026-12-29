"""1047. Remove All Adjacent Duplicates In String"""

PROBLEM = dict(
    num=1047,
    slug='remove-all-adjacent-duplicates-in-string',
    title='Remove All Adjacent Duplicates In String',
    diff='Easy',
    topic='Stack',
    spec=r"""
Repeatedly remove two adjacent equal letters from `s` until no such pair remains. Return the final string (it is unique).

**Example**
```
"abbaca" → "ca",   "azxxzy" → "ay"
```

**Constraints**
* `1 <= s.length <= 10^5`
""",
    test=r"""
static RemoveAdjacentDuplicates solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.removeDuplicates(s));
}

TEST(removesTable) {
    removes("abbaca", "ca");
    removes("azxxzy", "ay");
    removes("aa", "");
    removes("abc", "abc");
}
""",
    versions=[
        dict(
            name='Delete pairs repeatedly',
            idea='Search two equal neighbours, remove them, and begin from the front.',
            approach=r"""
**Simulation.** A deletion brings two new letters together, which may be equal again. Starting from the front each time is simple, but repeats much work.

* Time: **O(n²)** — up to `n / 2` deletions with one pass each.
* Space: **O(n)** — the text.
""",
            code=r"""
class RemoveAdjacentDuplicates {
public:
    std::string removeDuplicates(const std::string& s) {
        std::string text = s;
        int i = 1;
        while (i < std::ssize(text)) {
            if (text[i] == text[i - 1]) {
                text.erase(i - 1, i + 1 - (i - 1));
                i = 1;
            } else {
                ++i;
            }
        }
        return text;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  A.step('Search two equal neighbours.', A.chars('s', s)); for (;;) { let i = 1; while (i < s.length && s[i] !== s[i - 1]) i++; if (i >= s.length) break; A.step(`${s[i]}${s[i]} at ${i - 1}: delete the pair.`, A.chars('s', s, { hl: { [i - 1]: 'bad', [i]: 'bad' } })); s = s.slice(0, i - 1) + s.slice(i + 1); A.step(`${s.length} letters are left.`, A.chars('s', s || ' ')); } A.step('No pair is left.', A.chars('s', s || ' ')); A.step(`"${s}".`, A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('Deletions in a row', '"azxxzy"', () => run('azxxzy'));
A.scenario('Two separate pairs', '"abbaca"', () => run('abbaca'));
""",
        ),
        dict(
            name='Stack via string',
            idea='Use the result as a stack: a letter equal to the top cancels it, otherwise it is pushed.',
            approach=r"""
**Stack.** For each letter: if it equals the last kept letter, delete that letter; otherwise append it.

* Time: **O(n)** — O(1) per letter.
* Space: **O(n)** — the builder.
""",
            code=r"""
class RemoveAdjacentDuplicates {
public:
    std::string removeDuplicates(const std::string& s) {
        std::string sb;
        for (char c : s) {
            int last = std::ssize(sb) - 1;
            if (last >= 0 && sb[last] == c) sb.erase(last, 1);
            else sb += c;
        }
        return sb;
    }
};
""",
            trace=r"""
function run(s) {
  const st = [];
  [...s].forEach((c, i) => { const hit = st.length && st[st.length - 1] === c; if (hit) st.pop(); else st.push(c); A.step(hit ? `'${c}' matches the top: both vanish.` : `Push '${c}'.`, A.chars('s', s, { hl: { [i]: hit ? 'bad' : 'cur' } }), A.stack('kept', st)); });
  A.step(`Result: "${st.join('')}".`, A.text('Result', st.join(''), 'ok'));
}
A.scenario('Chain reaction', 's = "azxxzy"', () => run('azxxzy'));
""",
        ),
    ],
)
