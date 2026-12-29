"""451. Sort Characters By Frequency"""

PROBLEM = dict(
    num=451,
    slug='sort-characters-by-frequency',
    title='Sort Characters By Frequency',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Sort a string so that characters appearing more often come first; equal characters stay together. Among characters with the same count,
this project lists them in character-code order.

**Example**
```
"tree"   → "eert"
"cccaaa" → "aaaccc"
"Aabb"   → "bbAa"
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`; letters and digits
""",
    test=r"""
static FrequencySort solution;

static void sorts(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.frequencySort(s));
}

TEST(sortsTable) {
    sorts("tree", "eert");
    sorts("cccaaa", "aaaccc");
    sorts("Aabb", "bbAa");
    sorts("a", "a");
    sorts("2a554442", "4442255a");
}
""",
    versions=[
        dict(
            name='Sort the characters',
            idea='Count each character and sort all of them by their counts.',
            approach=r"""
**Library sort.** Sort the characters of the text by descending count. Equal counts are ordered by the character itself, so that copies stay together.

* Time: **O(n log n)** — sorting all characters.
* Space: **O(n)** — the list of characters.
""",
            code=r"""
class FrequencySort {
public:
    std::string frequencySort(const std::string& s) {
        std::vector<int> count(128);
        std::vector<char> letters;
        for (char c : s) {
            ++count[c];
            letters.push_back(c);
        }
        std::stable_sort(letters.begin(), letters.end(),
                         [&](char a, char b) { return count[a] != count[b] ? count[b] < count[a] : a < b; });
        std::string out;
        for (char c : letters) out += c;
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s) {
  const C = {}; A.step('Count the characters.', A.chars('s', s)); [...s].forEach((c, i) => { C[c] = (C[c] || 0) + 1; A.step(`${c}: ${C[c]}.`, A.chars('s', s, { hl: { [i]: 'cur' } }), A.map('count', C, { hl: c })); }); const r = [...s].sort((a, b) => C[b] - C[a] || (a < b ? -1 : a > b ? 1 : 0)); A.step('Sort by count, equal counts by character.', A.chars('sorted', r), A.map('count', C)); A.step(`${r.join('')}.`, A.text('Result', r.join(''), 'ok'));
}
A.scenario('One letter twice', '"tree"', () => run('tree'));
A.scenario('Digits and letters', '"2a554442"', () => run('2a554442'));
""",
        ),
        dict(
            name='Bucket sort by count',
            idea='Count the characters, then bucket them by count and read the buckets from high to low.',
            approach=r"""
**Buckets.** Count every character (128 counters). Counts are at most `n`, so put each character in bucket `count`. Walk the buckets
from `n` down to 1 and write each character `count` times.

* Time: **O(n)** — counting, plus `n + 128` bucket work.
* Space: **O(n)** — the buckets and output.
""",
            code=r"""
class FrequencySort {
public:
    std::string frequencySort(const std::string& s) {
        std::vector<int> count(128);
        for (char c : s) ++count[c];
        std::vector<std::string> buckets(s.size() + 1);  // buckets[f]: the characters that occur f times
        for (int c = 0; c < 128; ++c) {
            if (count[c] > 0) buckets[count[c]] += static_cast<char>(c);
        }
        std::string out;
        for (int f = std::ssize(s); f > 0; --f) {
            for (char c : buckets[f]) out.append(f, c);
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  const cnt = {}; [...s].forEach(c => (cnt[c] = (cnt[c] || 0) + 1));
  A.step('Count every character.', A.chars('s', s), A.map('counts', cnt));
  const buckets = Array.from({ length: s.length + 1 }, () => []);
  Object.keys(cnt).sort().forEach(c => buckets[cnt[c]].push(c));
  A.step('Bucket i holds the characters that appear exactly i times.', A.arr('buckets', buckets.map(b => b.join('') || '·')));
  let out = '';
  for (let f = s.length; f > 0; f--) if (buckets[f].length) { buckets[f].forEach(c => (out += c.repeat(f))); A.step(`Bucket ${f}: write ${buckets[f].map(c => `'${c}' × ${f}`).join(', ')}.`, A.arr('buckets', buckets.map(b => b.join('') || '·'), { hl: { [f]: 'cur' } }), A.chars('output', out)); }
  A.step(`Result: "${out}".`, A.text('Result', out, 'ok'));
}
A.scenario('Example', '"tree"', () => run('tree'));
A.scenario('Mixed', '"2a554442"', () => run('2a554442'));
""",
        ),
    ],
)
