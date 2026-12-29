"""336. Palindrome Pairs"""

PROBLEM = dict(
    num=336,
    slug='palindrome-pairs',
    title='Palindrome Pairs',
    diff='Hard',
    topic='Hashmap',
    spec=r"""
Return all pairs `[i, j]`, `i != j`, for which `words[i] + words[j]` is a palindrome. All words are different.

**Example**
```
["abcd","dcba","lls","s","sssll"] → [[0,1],[1,0],[3,2],[2,4]]
["bat","tab","cat"]               → [[0,1],[1,0]]
["a",""]                          → [[0,1],[1,0]]
```

**Constraints**
* up to `5000` words with up to `300` letters
""",
    test=r"""
static PalindromePairs solution;

static std::vector<std::vector<int>> solve(const std::vector<std::string>& words) {
    std::vector<std::vector<int>> out = solution.palindromePairs(words);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({{0, 1}, {1, 0}, {2, 4}, {3, 2}}, solve({"abcd", "dcba", "lls", "s", "sssll"}));
    expectEqual({{0, 1}, {1, 0}}, solve({"bat", "tab", "cat"}));
    expectEqual({{0, 1}, {1, 0}}, solve({"a", ""}));
    expectEqual({}, solve({"abc", "abd"}));
}
""",
    versions=[
        dict(
            name='Test all pairs',
            idea='Join each pair and check whether the result is a palindrome.',
            approach=r"""
**Brute force.** Compare letters from both ends of the joined word without building it.

* Time: **O(w² · l)** — all pairs, each checked in O(l).
* Space: **O(1)** — besides the result.
""",
            code=r"""
class PalindromePairs {
public:
    std::vector<std::vector<int>> palindromePairs(const std::vector<std::string>& words) {
        std::vector<std::vector<int>> out;
        for (int i = 0; i < std::ssize(words); ++i)
            for (int j = 0; j < std::ssize(words); ++j)
                if (i != j && palindrome(words[i], words[j])) out.push_back({i, j});
        return out;
    }

private:
    bool palindrome(const std::string& a, const std::string& b) {
        int n = std::ssize(a) + std::ssize(b);
        for (int i = 0; i < n / 2; ++i)
            if (at(a, b, i) != at(a, b, n - 1 - i)) return false;
        return true;
    }

    char at(const std::string& a, const std::string& b, int i) {
        return i < std::ssize(a) ? a[i] : b[i - std::ssize(a)];
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(W) {
  const o = []; A.step('Join every pair of words.', A.arr('words', W)); W.forEach((a, i) => W.forEach((b, j) => { if (i === j) return; const s = a + b, p = s === [...s].reverse().join(''); if (p) o.push(`${i}, ${j}`); A.step(`"${a}" + "${b}" = "${s}": ${p ? 'a palindrome' : 'no palindrome'}.`, A.arr('words', W, { hl: { [i]: p ? 'ok' : 'cur', [j]: p ? 'ok' : 'alt' } }), A.arr('pairs', o, { noIdx: true })); })); A.step(`${o.length} pairs.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Three words', '"bat", "tab", "cat"', () => run(['bat', 'tab', 'cat']));
""",
        ),
        dict(
            name='Split each word and look up the reverse',
            idea='If one part of a word is a palindrome, the reverse of the other part is the partner.',
            approach=r"""
**Two cases.** Map each reversed word to its index. Split a word into `left + right`. If `left` is a palindrome and `right` is the reverse of another word, that word belongs in front. If `right` is a palindrome and `left` is the reverse of another word, it belongs behind. Skip the empty right part in the second case, as the same pair is found by the other word.

* Time: **O(w · l²)** — `w` words of length `l`, each with `l` splits that cost O(l).
* Space: **O(w · l)** — the map.
""",
            code=r"""
class PalindromePairs {
public:
    std::vector<std::vector<int>> palindromePairs(const std::vector<std::string>& words) {
        MyHashMap<std::string, int> reversed;
        for (int i = 0; i < std::ssize(words); ++i) reversed[std::string(words[i].rbegin(), words[i].rend())] = i;
        std::vector<std::vector<int>> out;
        for (int i = 0; i < std::ssize(words); ++i) {
            const std::string& w = words[i];
            for (int cut = 0; cut <= std::ssize(w); ++cut) {
                if (palindrome(w, 0, cut - 1)) {
                    std::optional<int> j = reversed.get(w.substr(cut));
                    if (j.has_value() && (*j) != i) out.push_back({*j, i});
                }
                if (cut < std::ssize(w) && palindrome(w, cut, static_cast<int>(w.size()) - 1)) {
                    std::optional<int> j = reversed.get(w.substr(0, cut));
                    if (j.has_value() && (*j) != i) out.push_back({i, *j});
                }
            }
        }
        return out;
    }

private:
    bool palindrome(const std::string& s, int i, int j) {
        while (i < j)
            if (s[i++] != s[j--]) return false;
        return true;
    }
};
""",
            trace=r"""
function run(W) {
  const r = s => [...s].reverse().join(''), P = s => s === r(s), M = Object.fromEntries(W.map((w, i) => [r(w), i])), o = []; A.step('Store the reverse of every word.', A.arr('words', W), A.map('reversed word: index', M)); W.forEach((w, i) => { const f = []; for (let c = 0; c <= w.length; c++) { const l = w.slice(0, c), q = w.slice(c); if (P(l) && M[q] !== undefined && M[q] !== i) { o.push([M[q], i]); f.push([M[q], i, `"${l}" is a palindrome and "${q}" is the reverse of word ${M[q]}`]); } if (q && P(q) && M[l] !== undefined && M[l] !== i) { o.push([i, M[l]]); f.push([i, M[l], `"${q}" is a palindrome and "${l}" is the reverse of word ${M[l]}`]); } } if (!f.length) A.step(`"${w}": no split leads to a partner.`, A.arr('words', W, { hl: { [i]: 'cur' } })); f.forEach(([a, b, t], k) => A.step(`"${w}": ${t}. Pair: "${W[a]}" + "${W[b]}".`, A.arr('words', W, { hl: { [a]: 'ok', [b]: 'ok' } }), A.arr('pairs', o.slice(0, o.length - f.length + k + 1).map(p => p.join(', ')), { noIdx: true }))); }); A.step(`${o.length} pairs.`, A.arr('Result', o.map(p => p.join(', ')), { noIdx: true }));
}
A.scenario('Words of different length', '5 words', () => run(['abcd', 'dcba', 'lls', 's', 'sssll']));
A.scenario('With an empty word', '3 words', () => run(['a', '', 'ab']));
""",
        ),
    ],
)
