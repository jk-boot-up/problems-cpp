"""940. Distinct Subsequences II"""

PROBLEM = dict(
    num=940,
    slug='distinct-subsequences-ii',
    title='Distinct Subsequences II',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Return the number of different non-empty subsequences of `s`, modulo `10^9 + 7`.

**Example**
```
"abc" → 7
"aba" → 6   (a, b, ab, ba, aa, aba)
"aaa" → 3
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters
""",
    test=r"""
static DistinctSubsequences solution;

TEST(examples) {
    expectEqual(7, solution.distinctSubseqII("abc"));
    expectEqual(6, solution.distinctSubseqII("aba"));
    expectEqual(3, solution.distinctSubseqII("aaa"));
}
""",
    versions=[
        dict(
            name='Collect them in a set',
            idea='Build all subsequences and let a set remove the duplicates.',
            approach=r"""
**Brute force.** For each letter, take a copy of the set and append the letter to every string. The empty string is removed at the end.

* Time: **O(n · 2^n)** — up to `2^n` strings.
* Space: **O(n · 2^n)** — the set.
""",
            code=r"""
class DistinctSubsequences {
public:
    int distinctSubseqII(const std::string& s) {
        MyHashSet<std::string> all;
        all.insert("");
        for (char c : s) {
            std::vector<std::string> longer;
            for (const std::string& t : all) longer.push_back(t + c);
            for (const std::string& t : longer) all.insert(t);
        }
        return (std::ssize(all) - 1) % 1'000'000'007;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(s) {
  const S = new Set(['']); const V = h => A.arr('set', [...S].map(x => x || 'empty'), { noIdx: true, hl: h }); A.step('Begin with the empty string.', A.chars('s', s), V({})); [...s].forEach((c, i) => { const b = S.size, a = [...S].map(x => x + c); a.forEach(x => S.add(x)); A.step(`${c}: ${a.length} strings are built, ${S.size - b} of them are new.`, A.chars('s', s, { hl: { [i]: 'cur' } }), V(Object.fromEntries([...Array(S.size - b).keys()].map(k => [b + k, 'ok'])))); }); A.step('Without the empty string.', A.vars({ strings: S.size - 1 })); A.step(`${S.size - 1} different subsequences.`, A.text('Result', S.size - 1, 'ok'));
}
A.scenario('A letter comes back', '"aba"', () => run('aba'));
""",
        ),
        dict(
            name='Count by last letter',
            idea='All subsequences that end with a letter are replaced when this letter appears again.',
            approach=r"""
**Endings.** `ends[c]` is the number of different subsequences that end with `c`. For a new letter `c`, append it to every subsequence so far and to the empty one: `total + 1` strings. Every old string ending with `c` is among them, so this value replaces the old one instead of being added.

* Time: **O(n)** — constant work per letter.
* Space: **O(1)** — 26 values and the total.
""",
            code=r"""
class DistinctSubsequences {
public:
    int distinctSubseqII(const std::string& s) {
        int mod = 1'000'000'007;
        std::vector<long long> ends(26);
        long long total = 0;
        for (char c : s) {
            long long now = (total + 1) % mod;
            total = (total + now - ends[c - 'a'] + mod) % mod;
            ends[c - 'a'] = now;
        }
        return static_cast<int>(total);
    }
};
""",
            trace=r"""
function run(s) {
  const E = {}, S = new Set(); let t = 0; A.step('Count the subsequences by their last letter.', A.chars('s', s)); [...s].forEach((c, i) => { const n = t + 1, o = E[c] || 0; t = t + n - o; E[c] = n; [...S, ''].forEach(x => S.add(x + c)); A.step(`${c}: append it to all ${n - 1} strings and to the empty one: ${n} ending with ${c}${o ? `, replacing the old ${o}` : ''}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('ending with', E, { hl: c }), A.arr('all strings', [...S].sort((x, y) => x.length - y.length || (x < y ? -1 : 1)), { noIdx: true }), A.vars({ total: t })); }); A.step(`${t} different subsequences.`, A.text('Result', t, 'ok'));
}
A.scenario('A letter comes back', '"abac"', () => run('abac'));
A.scenario('Only equal letters', '"aaa"', () => run('aaa'));
""",
        ),
    ],
)
