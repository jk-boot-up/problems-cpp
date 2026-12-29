"""3076. Shortest Uncommon Substring in an Array"""

PROBLEM = dict(
    num=3076,
    slug='shortest-uncommon-substring-in-an-array',
    title='Shortest Uncommon Substring in an Array',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
For each string of `arr`, return its shortest substring that occurs in no other string of the array. For equal lengths, take the lexicographically smallest one; if there is none, return `""`.

**Example**
```
["cab","ad","bad","c"] → ["ab","","ba",""]
["abc","bcd","abcd"]   → ["","","abcd"]
```

**Constraints**
* up to `100` strings with up to `20` letters
""",
    test=r"""
static UncommonSubstring solution;

TEST(examples) {
    expectEqual({"ab", "", "ba", ""}, solution.shortestSubstrings({"cab", "ad", "bad", "c"}));
    expectEqual({"", "", "abcd"}, solution.shortestSubstrings({"abc", "bcd", "abcd"}));
    expectEqual({"aa", "b"}, solution.shortestSubstrings({"aa", "ab"}));
}
""",
    versions=[
        dict(
            name='Search in all other words',
            idea='Test each substring directly against every other word.',
            approach=r"""
**Brute force.** Go through the lengths in ascending order and ask all other words with `contains`.

* Time: **O(n² · L⁴)** — `L²` substrings per word, each searched in `n` words in up to `L²` steps.
* Space: **O(L)** — one substring at a time.
""",
            code=r"""
class UncommonSubstring {
public:
    std::vector<std::string> shortestSubstrings(const std::vector<std::string>& arr) {
        std::vector<std::string> out(arr.size());
        for (int w = 0; w < std::ssize(arr); ++w) {
            out[w] = "";
            for (int length = 1; length <= std::ssize(arr[w]) && out[w].empty(); ++length) {
                for (int i = 0; i + length <= std::ssize(arr[w]); ++i) {
                    std::string part = arr[w].substr(i, length);
                    bool better = out[w].empty() || part.compare(out[w]) < 0;
                    if (better && isUncommon(arr, w, part)) out[w] = part;
                }
            }
        }
        return out;
    }

private:
    bool isUncommon(const std::vector<std::string>& arr, int own, const std::string& part) {
        for (int i = 0; i < std::ssize(arr); ++i)
            if (i != own && arr[i].find(part) != std::string::npos) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W) {
  const R = W.map(() => '?'), q = r => r.map(x => (x === '' ? '""' : x)); A.step('Search each substring in the other words.', A.arr('arr', W)); W.forEach((w, k) => { let b = ''; for (let l = 1; l <= w.length && !b; l++) for (let i = 0; i + l <= w.length; i++) { const p = w.slice(i, i + l), j = W.findIndex((o, x) => x !== k && o.includes(p)); if (j < 0 && (!b || p < b)) b = p; A.step(j < 0 ? `${p} is in no other word.` : `${p} is also in ${W[j]}.`, A.chars('word', w, { range: [i, i + l - 1] }), A.arr('arr', W, { hl: { [k]: 'cur', [j]: 'bad' } }), A.arr('answer', q(R))); } R[k] = b; }); A.step('All words are done.', A.arr('Result', q(R)));
}
A.scenario('Two words without an answer', '4 words', () => run(['cab', 'ad', 'bad', 'c']));
""",
        ),
        dict(
            name='Count the words per substring',
            idea='A substring is uncommon if exactly one word contains it.',
            approach=r"""
**Two passes.** First, count for every substring in how many different words it occurs; a set per word avoids counting it twice. Then go through the substrings of each word by length. If the count is 1, the substring belongs only to this word.

* Time: **O(n · L³)** — each word has about `L²` substrings with up to `L` letters.
* Space: **O(n · L³)** — the stored substrings.
""",
            code=r"""
class UncommonSubstring {
public:
    std::vector<std::string> shortestSubstrings(const std::vector<std::string>& arr) {
        MyHashMap<std::string, int> words;
        for (const std::string& word : arr) {
            MyHashSet<std::string> own;
            for (int i = 0; i < std::ssize(word); ++i)
                for (int j = i + 1; j <= std::ssize(word); ++j)
                    if (own.insert(word.substr(i, j - i))) ++words[word.substr(i, j - i)];
        }
        std::vector<std::string> out(arr.size());
        for (int w = 0; w < std::ssize(arr); ++w) out[w] = shortest(arr[w], words);
        return out;
    }

private:
    std::string shortest(const std::string& word, const MyHashMap<std::string, int>& words) {
        for (int length = 1; length <= std::ssize(word); ++length) {
            std::string best = "";
            for (int i = 0; i + length <= std::ssize(word); ++i) {
                std::string part = word.substr(i, length);
                if (words.at(part) == 1 && (best.empty() || part.compare(best) < 0)) best = part;
            }
            if (!best.empty()) return best;
        }
        return "";
    }
};
""",
            trace=r"""
function run(W) {
  const C = {}, R = W.map(() => '?'), subs = w => { const s = new Set(); for (let i = 0; i < w.length; i++) for (let j = i + 1; j <= w.length; j++) s.add(w.slice(i, j)); return [...s]; }; A.step('First count the words for each substring.', A.arr('arr', W)); W.forEach((w, i) => { const S = subs(w); S.forEach(x => (C[x] = (C[x] || 0) + 1)); A.step(`${w}: ${S.join(', ')}.`, A.arr('arr', W, { hl: { [i]: 'cur' } }), A.map('words per substring', C)); }); W.forEach((w, i) => { let b = ''; for (let l = 1; l <= w.length && !b; l++) { const P = subs(w).filter(x => x.length === l); b = P.filter(x => C[x] === 1).sort()[0] || ''; A.step(`${w}, length ${l}: ${P.map(x => `${x} in ${C[x]}`).join(', ')}${b ? `. Take ${b}` : ''}.`, A.arr('arr', W, { hl: { [i]: b ? 'ok' : 'cur' } }), A.map('words per substring', C, { hl: b })); } R[i] = b; A.step(b ? `Answer for ${w}: ${b}.` : `Every substring of ${w} occurs elsewhere.`, A.arr('answer', R.map(x => (x === '' ? '""' : x)), { hl: { [i]: b ? 'ok' : 'bad' } })); }); A.step('All words are done.', A.arr('Result', R.map(x => (x === '' ? '""' : x))));
}
A.scenario('Two words without an answer', '4 words', () => run(['cab', 'ad', 'bad', 'c']));
A.scenario('Two similar words', '2 words', () => run(['aa', 'ab']));
""",
        ),
    ],
)
