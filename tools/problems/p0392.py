"""392. Is Subsequence"""

PROBLEM = dict(
    num=392,
    slug='is-subsequence',
    title='Is Subsequence',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Return `true` if `s` is a **subsequence** of `t`: that is, `s` can be formed by deleting some (possibly zero) characters
of `t` without changing the order of the rest.

**Example 1**
```
Input:  s = "abc", t = "ahbgdc"
Output: true
```

**Example 2**
```
Input:  s = "axc", t = "ahbgdc"
Output: false
```

**Constraints**
* `0 <= s.length <= 100`, `0 <= t.length <= 10^4`, lowercase letters only.
""",
    test=r"""
static IsSubsequence solution;

TEST(found) { expectTrue(solution.isSubsequence("abc", "ahbgdc")); }

TEST(notFound) { expectFalse(solution.isSubsequence("axc", "ahbgdc")); }

TEST(emptyIsAlwaysSubsequence) { expectTrue(solution.isSubsequence("", "abc")); }
""",
    versions=[
        dict(
            name='Recursion',
            idea='Compare the first characters and continue with the rests.',
            approach=r"""
**Two rules.** An empty `s` is always contained. If the first characters are equal, both move on; otherwise, only `t` does.

* Time: **O(n)** — `n` is the length of `t`; one call per character.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) { return contained(s, 0, t, 0); }

private:
    bool contained(const std::string& s, int i, const std::string& t, int j) {
        if (i == std::ssize(s)) return true;
        if (j == std::ssize(t)) return false;
        return contained(s, s[i] == t[j] ? i + 1 : i, t, j + 1);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, t) {
  A.step('Compare the first characters.', A.chars('s', s), A.chars('t', t)); const f = (i, j) => { if (i === s.length) { A.step('s is used up.', A.chars('s', s, { hl: Object.fromEntries([...s].map((_, k) => [k, 'ok'])) })); return true; } if (j === t.length) { A.step(`t is used up, but ${s.slice(i)} is still missing.`, A.chars('s', s, { hl: { [i]: 'bad' } })); return false; } const e = s[i] === t[j]; A.step(e ? `${s[i]} found: both move on.` : `${t[j]} is not ${s[i]}: only t moves on.`, A.chars('s', s, { hl: { [i]: e ? 'ok' : 'cur' } }), A.chars('t', t, { hl: { [j]: e ? 'ok' : 'bad' } }), A.vars({ depth: j })); return f(e ? i + 1 : i, j + 1); }; const r = f(0, 0); A.step(r ? 'A subsequence.' : 'Not a subsequence.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('Contained', '"abc" in "ahbgdc"', () => run('abc', 'ahbgdc'));
A.scenario('Letter is missing', '"axc" in "ahbgdc"', () => run('axc', 'ahbgdc'));
""",
        ),
        dict(
            name='Two pointers',
            idea='Walk through t once; advance the pointer in s each time its current character appears.',
            approach=r"""
**Two pointers.** `i` walks `s`, `j` walks `t`. Whenever `s[i] == t[j]`, advance `i`. Always advance `j`.
`s` is a subsequence if `i` reaches `s.size()`.

* Time: **O(n)** — n is the length of t; each character of t is checked once.
* Space: **O(1)** — two indices.
""",
            code=r"""
class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) {
        int i = 0;
        for (int j = 0; j < std::ssize(t) && i < std::ssize(s); ++j) {
            if (s[i] == t[j]) {
                ++i;
            }
        }
        return i == std::ssize(s);
    }
};
""",
            trace=r"""
function run(s, t) {
  let i = 0;
  const hs = [], ht = [];
  A.step('Walk through t once. Each time t has the next character we need from s, move forward in s.', A.chars('s', s, { ptr: [[0, 'i']] }), A.chars('t', t, { ptr: [[0, 'j']] }));
  for (let j = 0; j < t.length && i < s.length; j++) {
    if (s[i] === t[j]) { hs.push([i, 'ok']); ht.push([j, 'ok']); A.step(`t[${j}] = '${t[j]}' is the character we need. Matched s[${i}].`, A.chars('s', s, { ptr: [[i + 1, 'i']], hl: hs.slice() }), A.chars('t', t, { ptr: [[j, 'j']], hl: ht.concat([[j, 'cur']]) })); i++; }
    else A.step(`t[${j}] = '${t[j]}' is not '${s[i]}'. Skip it.`, A.chars('s', s, { ptr: [[i, 'i']], hl: hs.concat([[i, 'sel']]) }), A.chars('t', t, { ptr: [[j, 'j']], hl: ht.concat([[j, 'dim']]) }));
  }
  const ok = i === s.length;
  A.step(ok ? 'Every character of s was found in order, so the answer is true.' : `t ran out before we found '${s[i]}', so the answer is false.`, A.chars('s', s, { hl: ok ? hs : hs.concat([[i, 'bad']]) }), A.chars('t', t, { hl: ht }), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Is a subsequence', 's = "abc", t = "ahbgdc"', () => run('abc', 'ahbgdc'));
A.scenario('Not a subsequence', 's = "axc", t = "ahbgdc"', () => run('axc', 'ahbgdc'));
""",
        ),
        dict(
            name='Positions of each letter',
            idea='Prepare sorted positions, then jump with a binary search.',
            approach=r"""
**Good for many questions.** For each letter, store where it occurs in `t`. For the next character of `s`, search the first position behind the current one. With many texts `s` for the same `t`, the preparation happens only once.

* Time: **O(n + m log n)** — preparation, then one search for each of the `m` characters.
* Space: **O(n)** — all positions.
""",
            code=r"""
class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) {
        std::vector<std::vector<int>> positions(26);
        for (int j = 0; j < std::ssize(t); ++j) positions[t[j] - 'a'].push_back(j);
        int next = 0;
        for (char c : s) {
            const std::vector<int>& places = positions[c - 'a'];
            auto place = std::lower_bound(places.begin(), places.end(), next);
            if (place == places.end()) return false;
            next = *place + 1;
        }
        return true;
    }
};
""",
            tc='logn',
            sc='n',
            trace=r"""
function run(s, t) {
  const P = {}; [...t].forEach((c, j) => (P[c] ??= []).push(j)); const M = c => A.map('positions', Object.fromEntries(Object.entries(P).map(([k, v]) => [k, v.join(', ')])), { hl: c }); A.step('Store the positions of each letter.', A.chars('t', t), M('')); let n = 0; const H = {}; for (let i = 0; i < s.length; i++) { const p = (P[s[i]] || []).find(x => x >= n), o = p !== undefined; if (o) H[p] = 'ok'; A.step(o ? `${s[i]}: the first position from ${n} on is ${p}.` : `${s[i]}: no position from ${n} on.`, A.chars('s', s, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('t', t, { hl: { ...H } }), M(s[i])); if (!o) { A.step('Not a subsequence.', A.text('Result', false, 'bad')); return; } n = p + 1; } A.step('All letters were found in order.', A.text('Result', true, 'ok'));
}
A.scenario('Contained', '"abc" in "ahbgdc"', () => run('abc', 'ahbgdc'));
A.scenario('Letter too early', '"acb" in "abac"', () => run('acb', 'abac'));
""",
        ),
    ],
)
