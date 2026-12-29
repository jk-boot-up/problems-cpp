"""3330. Find the Original Typed String I"""

PROBLEM = dict(
    num=3330,
    slug='find-the-original-typed-string-i',
    title='Find the Original Typed String I',
    diff='Easy',
    topic='Strings',
    spec=r"""
While typing, at most one key was pressed too long, so that its character appears more often than intended. Return how many different texts may have been intended when `word` appeared.

**Example**
```
"abbcccc" → 5
"abcd"    → 1
"aaaa"    → 4
```

**Constraints**
* `1 <= word.length <= 100`
""",
    test=r"""
static PossibleOriginals solution;

TEST(examples) {
    expectEqual(5, solution.possibleStringCount("abbcccc"));
    expectEqual(1, solution.possibleStringCount("abcd"));
    expectEqual(4, solution.possibleStringCount("aaaa"));
}
""",
    versions=[
        dict(
            name='Generate all texts',
            idea='Shorten each group in all ways and collect the results in a set.',
            approach=r"""
**Explicit list.** Deleting the first 1, 2, … characters of a group produces all candidates. The set shows that they are all different.

* Time: **O(n²)** — up to `n` texts of length `n`.
* Space: **O(n²)** — the texts.
""",
            code=r"""
class PossibleOriginals {
public:
    int possibleStringCount(const std::string& word) {
        MyHashSet<std::string> texts;
        texts.insert(word);
        for (int from = 0; from < std::ssize(word); ++from) {
            if (from > 0 && word[from] == word[from - 1]) continue;  // not the start of a group
            for (int to = from + 1; to < std::ssize(word) && word[to] == word[from]; ++to)
                texts.insert(word.substr(0, from) + word.substr(to));
        }
        return std::ssize(texts);
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(w) {
  const S = new Set([w]); A.step('The word itself.', A.chars('word', w), A.hashTable('texts', S)); for (let f = 0; f < w.length; f++) { if (f && w[f] === w[f - 1]) continue; let t = f + 1; if (w[t] !== w[f]) { A.step(`${w[f]} stands alone.`, A.chars('word', w, { hl: { [f]: 'cur' } })); continue; } for (; w[t] === w[f]; t++) { const x = w.slice(0, f) + w.slice(t); S.add(x); A.step(`Delete ${t - f} of the group ${w[f]}: ${x}.`, A.chars('word', w, { hl: Object.fromEntries([...Array(t - f).keys()].map(k => [f + k, 'bad'])) }), A.hashTable('texts', S, { hl: x })); } } A.step(`${S.size} possible texts.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Two groups', '"abbcccc"', () => run('abbcccc'));
""",
        ),
        dict(
            name='Count equal neighbours',
            idea='Each character that repeats the one before it could be one too many.',
            approach=r"""
**One group at a time.** Either everything is as intended: 1 text. Or one group of `L` equal characters was meant to be shorter: `L - 1` possibilities. The sum of all `L - 1` is the number of equal neighbours.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PossibleOriginals {
public:
    int possibleStringCount(const std::string& word) {
        int count = 1;
        for (int i = 1; i < std::ssize(word); ++i)
            if (word[i] == word[i - 1]) ++count;
        return count;
    }
};
""",
            trace=r"""
function run(w) {
  let c = 1; A.step('The word itself is one possibility.', A.chars('word', w), A.vars({ count: c })); for (let i = 1; i < w.length; i++) { const e = w[i] === w[i - 1]; if (e) c++; A.step(e ? `${w[i]} repeats its neighbour: one more possibility.` : `${w[i]} differs from ${w[i - 1]}.`, A.chars('word', w, { hl: { [i - 1]: e ? 'ok' : '', [i]: e ? 'ok' : 'cur' } }), A.vars({ count: c })); } A.step(`${c} possible text${c === 1 ? '' : 's'}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two groups', '"abbcccc"', () => run('abbcccc'));
A.scenario('No repetition', '"abcd"', () => run('abcd'));
""",
        ),
    ],
)
