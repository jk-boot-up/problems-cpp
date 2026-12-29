"""3474. Lexicographically Smallest Generated String"""

PROBLEM = dict(
    num=3474,
    slug='lexicographically-smallest-generated-string',
    title='Lexicographically Smallest Generated String',
    diff='Hard',
    topic='Greedy',
    spec=r"""
`str1` has length `n`, `str2` length `m`. A word of length `n + m - 1` is generated if, for every index `i`: with `str1[i] = 'T'`, the part of length `m` from `i` equals `str2`; with `'F'`, it does not. Return the lexicographically smallest generated word, or `""`.

**Example**
```
"TFTF", "ab"  → "ababa"
"TFTF", "abc" → ""
"F", "d"      → "a"
```

**Constraints**
* `1 <= n <= 10^4`, `1 <= m <= 500`
""",
    test=r"""
static GeneratedString solution;

TEST(examples) {
    expectEqual("ababa", solution.generateString("TFTF", "ab"));
    expectEqual("", solution.generateString("TFTF", "abc"));
    expectEqual("a", solution.generateString("F", "d"));
    expectEqual("bb", solution.generateString("FF", "a"));
    expectEqual("baaba", solution.generateString("FTFF", "aa"));
}
""",
    versions=[
        dict(
            name='Letter by letter with going back',
            idea='Try a first at each place and check every part as soon as it is complete.',
            approach=r"""
**Backtracking.** Letters after `b` are only necessary where `str2` is forced. So at each place, try `a`, `b` and the forced letter, in order. When a part of length `m` is complete, it must fit to its `T` or `F`. The first complete word is the smallest one.

* Time: **O(3^(n+m))** — in the worst case.
* Space: **O(n + m)** — the word and the recursion.
""",
            code=r"""
class GeneratedString {
public:
    std::string generateString(const std::string& str1, const std::string& str2) {
        std::string word;
        return extend(word, str1, str2) ? word : "";
    }

private:
    bool extend(std::string& word, const std::string& str1, const std::string& str2) {
        int place = std::ssize(word), m = std::ssize(str2);
        if (place >= m) {
            int i = place - m;
            if ((word.substr(i) == str2) != (str1[i] == 'T')) return false;
        }
        if (place == std::ssize(str1) + m - 1) return true;
        std::set<char> letters = {'a', 'b'};
        for (int i = std::max(0, place - m + 1); i <= std::min(place, static_cast<int>(str1.size()) - 1); ++i)
            if (str1[i] == 'T') letters.insert(str2[place - i]);
        for (char c : letters) {
            word += c;
            if (extend(word, str1, str2)) return true;
            word.resize(place);
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(p, q) {
  const n = p.length, m = q.length; let W = ''; A.step('Try the smallest letter first at each place.', A.chars('str1', p), A.chars('str2', q)); const f = () => { const l = W.length; if (l >= m) { const i = l - m, o = (W.slice(i) === q) === (p[i] === 'T'); A.step(`Part from ${i}: ${W.slice(i)} ${W.slice(i) === q ? 'equals' : 'differs from'} ${q}, and str1 says ${p[i]}: ${o ? 'fine' : 'go back'}.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, l - 1], hl: { [l - 1]: o ? 'ok' : 'bad' } })); if (!o) return false; } if (l === n + m - 1) return true; const L = new Set(['a', 'b']); for (let i = Math.max(0, l - m + 1); i <= Math.min(l, n - 1); i++) if (p[i] === 'T') L.add(q[l - i]); for (const c of [...L].sort()) { W += c; if (f()) return true; W = W.slice(0, l); } return false; }; const r = f(); A.step(r ? `${W}.` : 'No word can be generated.', A.text('Result', r ? W : '""', r ? 'ok' : 'bad'));
}
A.scenario('All places are forced', '"TFTF" and "ab"', () => run('TFTF', 'ab'));
A.scenario('Free places need a repair', '"TFFF" and "aa"', () => run('TFFF', 'aa'));
""",
        ),
        dict(
            name='Fill, then repair',
            idea='Write all forced letters, fill the rest with a, and change one letter where a forbidden match remains.',
            approach=r"""
**Three steps.** First write `str2` at every `T`; a contradiction means no solution. All other places are free and get `a`. Then test every `F` from left to right: if its part equals `str2`, one free letter must become `b`. The last free place in the part changes the word the least. If there is no free place, there is no solution.

* Time: **O(n · m)** — each part is compared once.
* Space: **O(n + m)** — the word and the marks.
""",
            code=r"""
class GeneratedString {
public:
    std::string generateString(const std::string& str1, const std::string& str2) {
        int n = std::ssize(str1), m = std::ssize(str2);
        std::string word(n + m - 1, '\0');
        for (int i = 0; i < n; ++i) {
            if (str1[i] == 'F') continue;
            for (int j = 0; j < m; ++j) {
                if (word[i + j] != 0 && word[i + j] != str2[j]) return "";
                word[i + j] = str2[j];
            }
        }
        std::vector<bool> free(word.size());
        for (int i = 0; i < std::ssize(word); ++i) {
            free[i] = word[i] == 0;
            if (free[i]) word[i] = 'a';
        }
        for (int i = 0; i < n; ++i) {
            if (str1[i] == 'T' || word.substr(i, m) != str2) continue;
            int j = i + m - 1;
            while (j >= i && !free[j]) --j;
            if (j < i) return "";
            word[j] = 'b';
            free[j] = false;
        }
        return word;
    }
};
""",
            trace=r"""
function run(p, q) {
  const n = p.length, m = q.length, W = new Array(n + m - 1).fill(''), H = {}; A.step('Write the second string at every T.', A.chars('str1', p), A.chars('str2', q), A.chars('word', W)); for (let i = 0; i < n; i++) { if (p[i] === 'F') continue; let c = -1; for (let j = 0; j < m; j++) { if (W[i + j] && W[i + j] !== q[j]) { c = i + j; break; } W[i + j] = q[j]; H[i + j] = 'sel'; } A.step(c < 0 ? `T at ${i}: write ${q}.` : `T at ${i}: place ${c} already holds ${W[c]}. Contradiction.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: { ...H, [c]: 'bad' } })); if (c >= 0) { A.step('No word can be generated.', A.text('Result', '""', 'bad')); return; } } const F = W.map(x => !x); W.forEach((x, i) => { if (!x) { W[i] = 'a'; H[i] = 'alt'; } }); A.step('Free places get an a.', A.chars('word', W, { hl: H })); for (let i = 0; i < n; i++) { if (p[i] === 'T') continue; const e = W.slice(i, i + m).join('') === q; if (!e) { A.step(`F at ${i}: ${W.slice(i, i + m).join('')} is different from ${q}.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: H })); continue; } let j = i + m - 1; while (j >= i && !F[j]) j--; if (j < i) { A.step(`F at ${i}: the part equals ${q}, and no place is free.`, A.chars('word', W, { range: [i, i + m - 1], hl: H })); A.step('No word can be generated.', A.text('Result', '""', 'bad')); return; } W[j] = 'b'; F[j] = false; H[j] = 'ok'; A.step(`F at ${i}: the part equals ${q}. Change the last free place ${j} to b.`, A.chars('str1', p, { hl: { [i]: 'cur' } }), A.chars('word', W, { range: [i, i + m - 1], hl: H })); } A.step(`${W.join('')}.`, A.text('Result', W.join(''), 'ok'));
}
A.scenario('All places are forced', '"TFTF" and "ab"', () => run('TFTF', 'ab'));
A.scenario('Free places need a repair', '"TFFF" and "aa"', () => run('TFFF', 'aa'));
A.scenario('Contradiction', '"TFTF" and "abc"', () => run('TFTF', 'abc'));
""",
        ),
    ],
)
