"""205. Isomorphic Strings"""

PROBLEM = dict(
    num=205,
    slug='isomorphic-strings',
    title='Isomorphic Strings',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Two strings `s` and `t` are **isomorphic** if the characters of `s` can be replaced to get `t`: every occurrence of a character
is replaced by the same character, and no two different characters map to the same character (a character may map to itself).

**Example 1**
```
Input:  s = "egg", t = "add"
Output: true
```

**Example 2**
```
Input:  s = "foo", t = "bar"
Output: false
```

**Example 3**
```
Input:  s = "paper", t = "title"
Output: true
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, `t.length == s.length`; any ASCII characters.
""",
    test=r"""
static IsomorphicStrings solution;

static void checks(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.isIsomorphic(s, t));
}

TEST(checksTable) {
    checks("egg", "add", true);
    checks("foo", "bar", false);
    checks("paper", "title", true);
    checks("badc", "baba", false);
    checks("ab", "aa", false);
}
""",
    versions=[
        dict(
            name='Compare first positions',
            idea='Both strings must show the same pattern of repetitions.',
            approach=r"""
**Library search.** Two strings are isomorphic if for each index, both letters occurred for the first time at the same position. `find` finds this position without any map. As the alphabet is limited, the search usually ends early.

* Time: **O(n · a)** — `a` different characters; `find` is only slow if a letter appears late, so at most O(n²).
* Space: **O(1)**
""",
            code=r"""
class IsomorphicStrings {
public:
    bool isIsomorphic(const std::string& s, const std::string& t) {
        for (int i = 0; i < std::ssize(s); ++i)
            if (static_cast<int>(s.find(s[i])) != static_cast<int>(t.find(t[i]))) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, t) {
  A.step('Compare the first positions of the letters.', A.chars('s', s), A.chars('t', t)); for (let i = 0; i < s.length; i++) { const a = s.indexOf(s[i]), b = t.indexOf(t[i]), o = a === b; A.step(`Index ${i}: ${s[i]} first at ${a}, ${t[i]} first at ${b}${o ? '' : ': different patterns'}.`, A.chars('s', s, { hl: { [a]: 'sel', [i]: o ? 'ok' : 'bad' } }), A.chars('t', t, { hl: { [b]: 'sel', [i]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not isomorphic.', A.text('Result', false, 'bad')); return; } } A.step('The patterns are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Same pattern', 'paper and title', () => run('paper', 'title'));
A.scenario('Two letters with one image', 'badc and baba', () => run('badc', 'baba'));
""",
        ),
        dict(
            name='Two-way mapping',
            idea='Map characters both ways (s→t and t→s); any conflicting mapping means not isomorphic.',
            approach=r"""
**Two maps.** Walk both strings together. If `s[i]` already maps to something other than `t[i]`, or `t[i]` is already the image
of a different character, return `false`. Otherwise record both directions.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two arrays of 256 entries.
""",
            code=r"""
class IsomorphicStrings {
public:
    bool isIsomorphic(const std::string& s, const std::string& t) {
        std::vector<int> sToT(256);
        std::vector<int> tToS(256);
        for (int i = 0; i < std::ssize(s); ++i) {
            char a = s[i], b = t[i];
            if (sToT[a] == 0 && tToS[b] == 0) {
                sToT[a] = b;
                tToS[b] = a;
            } else if (sToT[a] != b || tToS[b] != a) {
                return false;
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(s, t) {
  const st = new Map(), ts = new Map();
  A.step('Walk both strings together and build the mapping in both directions.', A.chars('s', s), A.chars('t', t), A.map('s → t', st), A.map('t → s', ts));
  for (let i = 0; i < s.length; i++) {
    const a = s[i], b = t[i];
    if ((st.has(a) && st.get(a) !== b) || (ts.has(b) && ts.get(b) !== a)) {
      A.step(st.has(a) && st.get(a) !== b ? `'${a}' already maps to '${st.get(a)}', but here it would map to '${b}'. Not isomorphic.` : `'${b}' is already the image of '${ts.get(b)}', so '${a}' cannot map to it. Not isomorphic.`, A.chars('s', s, { hl: { [i]: 'bad' } }), A.chars('t', t, { hl: { [i]: 'bad' } }), A.map('s → t', st), A.map('t → s', ts), A.text('Result', 'false', 'bad'));
      return;
    }
    const isNew = !st.has(a); st.set(a, b); ts.set(b, a);
    A.step(isNew ? `New pair: '${a}' ↔ '${b}'.` : `'${a}' → '${b}' is consistent with the mapping so far.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.chars('t', t, { hl: { [i]: 'cur' } }), A.map('s → t', st), A.map('t → s', ts));
  }
  A.step('Every pair was consistent in both directions. The strings are isomorphic.', A.text('Result', 'true', 'ok'));
}
A.scenario('Isomorphic', 's = "paper", t = "title"', () => run('paper', 'title'));
A.scenario('Two letters, one image', 's = "badc", t = "baba"', () => run('badc', 'baba'));
""",
        ),
    ],
)
