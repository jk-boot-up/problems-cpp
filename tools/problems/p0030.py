"""30. Substring with Concatenation of All Words"""

PROBLEM = dict(
    num=30,
    slug='substring-with-concatenation-of-all-words',
    title='Substring with Concatenation of All Words',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
You are given a string `s` and an array `words` of strings that all have the **same length**. A *concatenated substring* is a
substring of `s` made of every word in `words` exactly once, in any order. Return the starting indices of all concatenated
substrings in `s`, in any order.

**Example 1**
```
Input:  s = "barfoothefoobarman", words = ["foo","bar"]
Output: [0,9]
```

**Example 2**
```
Input:  s = "wordgoodgoodgoodbestword", words = ["word","good","best","word"]
Output: []
```

**Example 3**
```
Input:  s = "barfoofoobarthefoobarman", words = ["bar","foo","the"]
Output: [6,9,12]
```

**Constraints**
* `1 <= s.length <= 10^4`, `1 <= words.length <= 5000`, `1 <= words[i].length <= 30`
""",
    test=r"""
static SubstringConcatenation solution;

TEST(example1) { expectEqual({0, 9}, solution.findSubstring("barfoothefoobarman", {"foo", "bar"})); }

TEST(duplicateWordsNoMatch) {
    expectEqual({}, solution.findSubstring("wordgoodgoodgoodbestword", {"word", "good", "best", "word"}));
}

TEST(overlappingMatches) {
    expectEqual({6, 9, 12}, solution.findSubstring("barfoofoobarthefoobarman", {"bar", "foo", "the"}));
}

TEST(repeatedWord) {
    expectEqual({8}, solution.findSubstring("wordgoodgoodgoodbestword", {"word", "good", "best", "good"}));
}
""",
    versions=[
        dict(
            name='Check every start',
            idea='For each start index, cut k words and compare their counts with the required counts.',
            approach=r"""
**Brute force.** For each start `i` with room for `k` words, read the `k` consecutive chunks of length `L` and count them;
stop early when a chunk is not needed or is seen too often.

* Time: **O(n·k·L)** — n starts × k words × L characters to cut each word.
* Space: **O(k)** — the per-start count map.
""",
            code=r"""
class SubstringConcatenation {
public:
    std::vector<int> findSubstring(const std::string& s, const std::vector<std::string>& words) {
        std::vector<int> out;
        int L = std::ssize(words[0]), k = std::ssize(words);
        MyHashMap<std::string, int> need;
        for (const std::string& w : words) ++need[w];
        for (int i = 0; i + k * L <= std::ssize(s); ++i) {
            MyHashMap<std::string, int> seen;
            int j = 0;
            for (; j < k; ++j) {
                std::string w = s.substr(i + j * L, L);
                if ((++seen[w]) > need.getOrDefault(w, 0)) break;
            }
            if (j == k) out.push_back(i);
        }
        return out;
    }
};
""",
            tc='n2',
            trace=r"""
function run(s, words) {
  const L = words[0].length, k = words.length, need = new Map(), out = [];
  words.forEach(w => need.set(w, (need.get(w) || 0) + 1));
  for (let i = 0; i + k * L <= s.length; i++) {
    const seen = new Map(); let j = 0;
    for (; j < k; j++) { const w = s.slice(i + j * L, i + (j + 1) * L); seen.set(w, (seen.get(w) || 0) + 1); if (seen.get(w) > (need.get(w) || 0)) break; }
    const ok = j === k; if (ok) out.push(i);
    A.step(ok ? `Start ${i}: all ${k} words match.` : `Start ${i}: fails at word ${j + 1}.`, A.chars('s', s, { range: [i, i + k * L - 1], hl: ok ? [...Array(k * L).keys()].map(t => [i + t, 'ok']) : [[i + j * L, 'bad']] }), A.arr('found', out));
  }
  A.step(`Every start was checked from scratch. Starting indices: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Two words', 's = "barfoothefoobarman", words = ["foo","bar"]', () => run('barfoothefoobarman', ['foo', 'bar']));
""",
        ),
        dict(
            name='Word-step sliding window',
            idea='All words share one length L, so slide a word-sized window for each of the L starting offsets, counting words in the window.',
            approach=r"""
**Sliding window in word-sized steps.** Let `L` be the word length and `k` the number of words. For each offset `0..L-1`, slide
a window over `s` one word at a time, keeping a count of the words inside. If a word is not in `words`, reset the window. If a word
appears too often, drop words from the left until it doesn't. When the window holds `k` words, record its start.

* Time: **O(n·L)** — L offsets, each scanning about n / L words, and each word costs O(L) to cut out and hash.
* Space: **O(k)** — the two word-count maps.
""",
            code=r"""
class SubstringConcatenation {
public:
    std::vector<int> findSubstring(const std::string& s, const std::vector<std::string>& words) {
        std::vector<int> out;
        int L = std::ssize(words[0]), k = std::ssize(words), n = std::ssize(s);
        MyHashMap<std::string, int> need;
        for (const std::string& w : words) ++need[w];
        for (int offset = 0; offset < L; ++offset) {
            MyHashMap<std::string, int> have;
            int left = offset, count = 0;
            for (int right = offset; right + L <= n; right += L) {
                std::string w = s.substr(right, L);
                if (!need.contains(w)) {
                    have.clear();
                    count = 0;
                    left = right + L;
                    continue;
                }
                ++have[w];
                ++count;
                while (have.at(w) > need.at(w)) {
                    --have[s.substr(left, L)];
                    left += L;
                    --count;
                }
                if (count == k) {
                    out.push_back(left);
                    --have[s.substr(left, L)];
                    left += L;
                    --count;
                }
            }
        }
        std::sort(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(s, words) {
  const L = words[0].length, k = words.length, need = new Map(), out = [];
  words.forEach(w => need.set(w, (need.get(w) || 0) + 1));
  A.step(`Every word has length ${L}, so we scan s in chunks of ${L}, once for each of the ${L} possible offsets.`, A.chars('s', s), A.hashTable('need', need));
  for (let off = 0; off < L; off++) {
    const have = new Map(); let left = off, count = 0;
    for (let r = off; r + L <= s.length; r += L) {
      const w = s.slice(r, r + L);
      const chunk = []; for (let t = r; t < r + L; t++) chunk.push([t, 'cur']);
      if (!need.has(w)) { A.step(`Offset ${off}: "${w}" is not a word, so reset the window past it.`, A.chars('s', s, { hl: chunk.map(([t]) => [t, 'bad']) }), A.hashTable('have', have)); have.clear(); count = 0; left = r + L; continue; }
      have.set(w, (have.get(w) || 0) + 1); count++;
      while (have.get(w) > need.get(w)) { const d = s.slice(left, left + L); have.set(d, have.get(d) - 1); left += L; count--; }
      A.step(`Offset ${off}: add "${w}". The window holds ${count} of ${k} words.`, A.chars('s', s, { range: [left, r + L - 1], hl: chunk }), A.hashTable('have', have), A.arr('found', out));
      if (count === k) {
        out.push(left);
        A.step(`All ${k} words are present, so record start ${left}. Then slide past the first word.`, A.chars('s', s, { range: [left, r + L - 1], hl: [...Array(k * L).keys()].map(t => [left + t, 'ok']) }), A.arr('found', out, { hl: { [out.length - 1]: 'ok' } }));
        const d = s.slice(left, left + L); have.set(d, have.get(d) - 1); left += L; count--;
      }
    }
  }
  out.sort((a, b) => a - b);
  A.step(`Starting indices: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Two words', 's = "barfoothefoobarman", words = ["foo","bar"]', () => run('barfoothefoobarman', ['foo', 'bar']));
A.scenario('Overlapping matches', 's = "barfoofoobarthe", words = ["bar","foo","the"]', () => run('barfoofoobarthe', ['bar', 'foo', 'the']));
""",
        ),
    ],
)
