"""763. Partition Labels"""

PROBLEM = dict(
    num=763,
    slug='partition-labels',
    title='Partition Labels',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Split `s` into as many parts as possible so that each letter appears in at most one part. Return the part sizes in order.

**Example**
```
"ababcbacadefegdehijhklij" → [9,7,8]
"eccbbbbdec"               → [10]
```

**Constraints**
* `1 <= s.length <= 500`; lowercase letters.
""",
    test=r"""
static PartitionLabels solution;

TEST(examples) {
    expectEqual({9, 7, 8}, solution.partitionLabels("ababcbacadefegdehijhklij"));
    expectEqual({10}, solution.partitionLabels("eccbbbbdec"));
    expectEqual({1, 1, 1}, solution.partitionLabels("abc"));
}
""",
    versions=[
        dict(
            name='Merge the areas of the letters',
            idea='Each letter covers an area; overlapping areas belong together.',
            approach=r"""
**Intervals.** For every letter, take the area from its first to its last occurrence. This is "Merge Intervals": sort by start and join overlapping areas. There are at most 26 of them.

* Time: **O(26 · n)** — a search per letter; sorting 26 areas costs nothing in comparison.
* Space: **O(1)** — at most 26 areas.
""",
            code=r"""
class PartitionLabels {
public:
    std::vector<int> partitionLabels(const std::string& s) {
        std::vector<std::vector<int>> areas;
        for (char c = 'a'; c <= 'z'; ++c)
            if (static_cast<int>(s.find(c)) >= 0)
                areas.push_back({static_cast<int>(s.find(c)), static_cast<int>(s.rfind(c))});
        std::stable_sort(areas.begin(), areas.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> sizes;
        int start = 0, end = areas.front()[1];
        for (const std::vector<int>& area : areas) {
            if (area[0] > end) {
                sizes.push_back(end - start + 1);
                start = area[0];
            }
            end = std::max(end, area[1]);
        }
        sizes.push_back(end - start + 1);
        return sizes;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(s) {
  const L = [...new Set(s)].map(c => [c, s.indexOf(c), s.lastIndexOf(c)]).sort((a, b) => a[1] - b[1]), N = L.map(a => `${a[0]}: ${a[1]}–${a[2]}`), O = []; A.step('Find the area of each letter.', A.chars('s', s), A.arr('areas', N)); let b = 0, e = L[0][2]; L.forEach(([c, f, l], i) => { const n = f > e; if (n) { O.push(e - b + 1); b = f; } e = Math.max(e, l); A.step(n ? `${c} begins after ${b - 1}: the last part had ${O.at(-1)} letters.` : `${c} lies in the current part, which now reaches ${e}.`, A.chars('s', s, { range: [b, e] }), A.arr('areas', N, { hl: { [i]: n ? 'alt' : 'ok' } }), A.arr('sizes', O, { noIdx: true })); }); O.push(e - b + 1); A.step(`The last part has ${O.at(-1)} letters.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Three parts', '"ababcbacadefegdehijhklij"', () => run('ababcbacadefegdehijhklij'));
A.scenario('One part', '"eccbbbbdec"', () => run('eccbbbbdec'));
""",
        ),
        dict(
            name='Last-occurrence greedy',
            idea='A part must extend at least to the last occurrence of every letter it contains; cut as soon as that reach is met.',
            approach=r"""
**Reach.** Record each letter's last index. Scan, extending `end = max(end, last[c])`; when `i == end`, the part is closed.

* Time: **O(n)** — two passes.
* Space: **O(1)** — 26 last indices.
""",
            code=r"""
class PartitionLabels {
public:
    std::vector<int> partitionLabels(const std::string& s) {
        std::vector<int> last(26);
        for (int i = 0; i < std::ssize(s); ++i) last[s[i] - 'a'] = i;
        std::vector<int> sizes;
        int start = 0, end = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            end = std::max(end, last[s[i] - 'a']);
            if (i == end) {
                sizes.push_back(end - start + 1);
                start = i + 1;
            }
        }
        return sizes;
    }
};
""",
            trace=r"""
function run(s) {
  const last = {}; [...s].forEach((c, i) => (last[c] = i));
  const sizes = []; let start = 0, end = 0;
  A.step('Record the last position of every letter. A part must reach at least the last occurrence of each of its letters.', A.chars('s', s), A.map('last index', last));
  for (let i = 0; i < s.length; i++) {
    end = Math.max(end, last[s[i]]);
    if (i === end) { sizes.push(end - start + 1); A.step(`At ${i}, nothing in this part appears later. Cut: size ${end - start + 1}.`, A.chars('s', s, { range: [start, end], hl: Object.fromEntries([...Array(end - start + 1)].map((_, t) => [start + t, 'ok'])) }), A.arr('sizes', sizes)); start = i + 1; }
    else if (last[s[i]] === end && i > start) A.step(`'${s[i]}' appears again at ${last[s[i]]}, so this part must reach at least ${end}.`, A.chars('s', s, { range: [start, end], hl: { [i]: 'cur', [end]: 'alt' } }));
  }
}
A.scenario('Classic', 's = "ababcbacadefegdehijhklij"', () => run('ababcbacadefegdehijhklij'));
""",
        ),
    ],
)
