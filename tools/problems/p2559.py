"""2559. Count Vowel Strings in Ranges"""

PROBLEM = dict(
    num=2559,
    slug='count-vowel-strings-in-ranges',
    title='Count Vowel Strings in Ranges',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
For each query `[l, r]`, return how many of `words[l..r]` start and end with a vowel.

**Example**
```
["aba","bcb","ece","aa","e"], [[0,2],[1,4],[1,1]] → [2,3,0]
["a","e","i"], [[0,2],[0,1],[2,2]]                → [3,2,1]
```

**Constraints**
* up to `10^5` words and queries
""",
    test=r"""
static VowelStringsInRanges solution;

TEST(examples) {
    expectEqual({2, 3, 0}, solution.vowelStrings({"aba", "bcb", "ece", "aa", "e"}, {{0, 2}, {1, 4}, {1, 1}}));
    expectEqual({3, 2, 1}, solution.vowelStrings({"a", "e", "i"}, {{0, 2}, {0, 1}, {2, 2}}));
}
""",
    versions=[
        dict(
            name='Count for every query',
            idea='Walk through the range of each query.',
            approach=r"""
**Direct count.** Test each word in the range.

* Time: **O(q · n)** — a full range per query.
* Space: **O(1)** — besides the answers.
""",
            code=r"""
class VowelStringsInRanges {
public:
    std::vector<int> vowelStrings(const std::vector<std::string>& words, const std::vector<std::vector<int>>& queries) {
        std::vector<int> answer;
        for (const std::vector<int>& q : queries) {
            answer.push_back(static_cast<int>(
                std::count_if(words.begin() + q[0], words.begin() + q[1] + 1,
                              [](const std::string& w) { return isVowel(w.front()) && isVowel(w.back()); })));
        }
        return answer;
    }

private:
    static bool isVowel(char c) { return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'; }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(W, Q) {
  const g = w => /^[aeiou]/.test(w) && /[aeiou]$/.test(w); A.step('Look at every word of each range.', A.arr('words', W)); const r = Q.map(([a, b]) => { let n = 0; for (let i = a; i <= b; i++) { if (g(W[i])) n++; A.step(`Query ${a} to ${b}: "${W[i]}" ${g(W[i]) ? 'counts' : 'does not count'}.`, A.arr('words', W, { range: [a, b], hl: { [i]: g(W[i]) ? 'ok' : 'bad' } }), A.vars({ count: n })); } return n; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('LeetCode example', '5 words, 3 queries', () => run(['aba', 'bcb', 'ece', 'aa', 'e'], [[0, 2], [1, 4], [1, 1]]));
""",
        ),
        dict(
            name='Prefix counts',
            idea='Count good words up to each index once; every query is then one subtraction.',
            approach=r"""
**Prefix sums.** `count[i]` is the number of good words among the first `i`. The answer to `[l, r]` is `count[r + 1] - count[l]`.

* Time: **O(n + q)** — one pass over the words, O(1) per query.
* Space: **O(n)** — the prefix counts.
""",
            code=r"""
class VowelStringsInRanges {
public:
    std::vector<int> vowelStrings(const std::vector<std::string>& words, const std::vector<std::vector<int>>& queries) {
        std::vector<int> count(words.size() + 1);
        for (int i = 0; i < std::ssize(words); ++i) {
            const std::string& w = words[i];
            bool good = isVowel(w[0]) && isVowel(w.back());
            count[i + 1] = count[i] + (good ? 1 : 0);
        }
        std::vector<int> answer(queries.size());
        for (int q = 0; q < std::ssize(queries); ++q) answer[q] = count[queries[q][1] + 1] - count[queries[q][0]];
        return answer;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiou").find(c)) >= 0; }
};
""",
            trace=r"""
function run(W, Q) {
  const g = w => /^[aeiou]/.test(w) && /[aeiou]$/.test(w), c = [0]; A.step('Count words that start and end with a vowel.', A.arr('words', W)); W.forEach((w, i) => { c.push(c[i] + (g(w) ? 1 : 0)); A.step(`"${w}" ${g(w) ? 'counts' : 'does not count'}.`, A.arr('words', W, { hl: { [i]: g(w) ? 'ok' : 'bad' } }), A.arr('count', c, { hl: { [i + 1]: 'cur' } })); }); const r = Q.map(([a, b]) => { const x = c[b + 1] - c[a]; A.step(`Query ${a} to ${b}: ${c[b + 1]} − ${c[a]} = ${x}.`, A.arr('words', W, { range: [a, b] }), A.arr('count', c, { hl: { [b + 1]: 'ok', [a]: 'alt' } })); return x; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('LeetCode example', '5 words, 3 queries', () => run(['aba', 'bcb', 'ece', 'aa', 'e'], [[0, 2], [1, 4], [1, 1]]));
""",
        ),
    ],
)
