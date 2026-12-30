"""792. Number of Matching Subsequences"""

PROBLEM = dict(
    num=792,
    slug='number-of-matching-subsequences',
    title='Number of Matching Subsequences',
    diff='Medium',
    topic='Strings',
    spec=r"""
Return how many of the `words` are subsequences of `s`.

**Example**
```
"abcde", ["a","bb","acd","ace"]                          → 3
"dsahjpjauf", ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"] → 2
```

**Constraints**
* `s.length <= 5 * 10^4`, up to `5000` words with up to `50` letters
""",
    test=r"""
static MatchingSubsequences solution;

TEST(examples) {
    expectEqual(3, solution.numMatchingSubseq("abcde", {"a", "bb", "acd", "ace"}));
    expectEqual(2, solution.numMatchingSubseq("dsahjpjauf", {"ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"}));
    expectEqual(1, solution.numMatchingSubseq("aab", {"aa", "aaa"}));
}
""",
    versions=[
        dict(
            name='Scan s for each word',
            idea='Use two pointers for every word.',
            approach=r"""
**One word at a time.** Walk through `s` and move on in the word whenever the letters match.

* Time: **O(w · |s|)** — `w` words, one scan each.
* Space: **O(1)**
""",
            code=r"""
class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        int done = 0;
        for (const std::string& word : words) {
            int at = 0;
            for (int i = 0; i < std::ssize(s) && at < std::ssize(word); ++i)
                if (s[i] == word[at]) ++at;
            if (at == std::ssize(word)) ++done;
        }
        return done;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, W) {
  let d = 0; A.step('Scan the text for each word.', A.chars('s', s)); for (const w of W) { let p = 0; const h = {}; for (let i = 0; i < s.length && p < w.length; i++) if (s[i] === w[p]) { h[i] = 'ok'; p++; } const o = p === w.length; if (o) d++; A.step(`"${w}": ${o ? 'all letters found in order' : `no '${w[p]}' after "${w.slice(0, p)}"`}.`, A.chars('s', s, { hl: h }), A.vars({ finished: d })); } A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Three of four', '"abcde"', () => run('abcde', ['a', 'bb', 'acd', 'ace']));
""",
        ),
        dict(
            name='Binary search in letter positions',
            idea='Store the positions of each letter and jump to the next one after the current place.',
            approach=r"""
**Position lists.** For each letter, the indices in `s` are sorted. For a word, find the first position of the next letter that is larger than the last used one.

* Time: **O(|s| + L log |s|)** — a binary search per letter of the words.
* Space: **O(|s|)** — the positions.
""",
            code=r"""
class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        std::vector<std::vector<int>> places(26);
        for (int i = 0; i < std::ssize(s); ++i) places[s[i] - 'a'].push_back(i);
        int done = 0;
        for (const std::string& word : words) {
            int last = -1;
            for (int k = 0; k < std::ssize(word) && last < std::ssize(s); ++k) {
                const std::vector<int>& list = places[word[k] - 'a'];
                int lo = 0, hi = std::ssize(list);
                while (lo < hi) {
                    int mid = std::midpoint(lo, hi);
                    if (list[mid] > last) hi = mid;
                    else lo = mid + 1;
                }
                last = lo == std::ssize(list) ? static_cast<int>(s.size()) : list[lo];
            }
            if (last < std::ssize(s)) ++done;
        }
        return done;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, W) {
  const P = {}; [...s].forEach((c, i) => (P[c] ||= []).push(i)); let d = 0; const M = Object.fromEntries(Object.entries(P).map(([k, v]) => [k, v.join(', ')])); A.step('Store the positions of each letter.', A.chars('s', s), A.map('positions', M)); for (const w of W) { let l = -1; const u = []; for (const c of w) { const n = (P[c] || []).find(i => i > l); if (n === undefined) { l = Infinity; break; } l = n; u.push(n); } const o = l !== Infinity; if (o) d++; A.step(o ? `"${w}": positions ${u.join(' < ')}.` : `"${w}": no '${w[u.length]}' after position ${u.at(-1) ?? 'start'}.`, A.chars('s', s, { hl: Object.fromEntries(u.map(i => [i, o ? 'ok' : 'cur'])) }), A.map('positions', M), A.vars({ finished: d })); } A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Repeated letters', '"aabcb"', () => run('aabcb', ['ab', 'aab', 'cbb', 'bb']));
""",
        ),
        dict(
            name='Words waiting for a letter',
            idea='Read s once; each word waits in the bucket of its next needed letter.',
            approach=r"""
**Buckets.** Each word sits in the bucket of the letter it needs next. Reading a letter of `s` empties its bucket: every word there moves on to the bucket of its following letter, or is finished. No word looks at letters it does not need.

* Time: **O(|s| + L)** — `L` is the total length of all words.
* Space: **O(w)** — one entry per word.
""",
            code=r"""
class MatchingSubsequences {
public:
    int numMatchingSubseq(const std::string& s, const std::vector<std::string>& words) {
        std::vector<std::deque<std::vector<int>>> waiting;  // word and position
        for (int i = 0; i < 26; ++i) waiting.emplace_back();
        for (int w = 0; w < std::ssize(words); ++w) waiting[words[w][0] - 'a'].push_back({w, 0});
        int done = 0;
        for (char c : s) {
            std::deque<std::vector<int>>& bucket = waiting[c - 'a'];
            for (int left = std::ssize(bucket); left > 0; --left) {
                std::vector<int> e = std::move(bucket.front());
                bucket.pop_front();
                const std::string& word = words[e[0]];
                if (++e[1] == std::ssize(word)) ++done;
                else waiting[word[e[1]] - 'a'].push_back(e);
            }
        }
        return done;
    }
};
""",
            trace=r"""
function run(s, W) {
  const p = W.map(() => 0); let d = 0; const B = () => { const b = {}; W.forEach((w, i) => { if (p[i] < w.length) (b[w[p[i]]] ||= []).push(`${w.slice(0, p[i])}·${w.slice(p[i])}`); }); return Object.fromEntries(Object.entries(b).sort().map(([k, v]) => [k, v.join(', ')])); }; A.step('Each word waits for its next letter; the dot shows how far it is.', A.chars('s', s), A.map('waiting for', B())); [...s].forEach((c, i) => { const m = W.map((_, k) => k).filter(k => p[k] < W[k].length && W[k][p[k]] === c), f = []; m.forEach(k => { if (++p[k] === W[k].length) { d++; f.push(W[k]); } }); A.step(m.length ? `Letter ${c}: ${m.map(k => `"${W[k]}"`).join(', ')} move${m.length > 1 ? '' : 's'} on.${f.length ? ` Finished: ${f.map(x => `"${x}"`).join(', ')}.` : ''}` : `Letter ${c}: nobody waits for it.`, A.chars('s', s, { hl: { [i]: f.length ? 'ok' : 'cur' } }), A.map('waiting for', B()), A.vars({ finished: d })); }); A.step(`${d} words are subsequences.`, A.text('Result', d, 'ok'));
}
A.scenario('Three of four', '"abcde"', () => run('abcde', ['a', 'bb', 'acd', 'ace']));
A.scenario('Repeated letters', '"aabcb"', () => run('aabcb', ['ab', 'aab', 'cbb', 'bb']));
""",
        ),
    ],
)
