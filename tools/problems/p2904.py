"""2904. Shortest and Lexicographically Smallest Beautiful String"""

PROBLEM = dict(
    num=2904,
    slug='shortest-and-lexicographically-smallest-beautiful-string',
    title='Shortest and Lexicographically Smallest Beautiful String',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
A substring of the binary string `s` is beautiful if it contains exactly `k` ones. Return the shortest beautiful substring; among several, the lexicographically smallest one; `""` if there is none.

**Example**
```
"100011001", k = 3 → "11001"
"1011", k = 2      → "11"
"000", k = 1       → ""
```

**Constraints**
* `1 <= s.length <= 100`
""",
    test=r"""
static ShortestBeautifulSubstring solution;

TEST(examples) {
    expectEqual("11001", solution.shortestBeautifulSubstring("100011001", 3));
    expectEqual("11", solution.shortestBeautifulSubstring("1011", 2));
    expectEqual("", solution.shortestBeautifulSubstring("000", 1));
    expectEqual("1", solution.shortestBeautifulSubstring("0010", 1));
}
""",
    versions=[
        dict(
            name='All substrings by length',
            idea='Test the lengths in rising order and stop at the first with a hit.',
            approach=r"""
**Brute force.** For each length from `k` on, check all substrings, count their ones and keep the smallest one.

* Time: **O(n³)** — all substrings with a count each.
* Space: **O(n)** — the best substring.
""",
            code=r"""
class ShortestBeautifulSubstring {
public:
    std::string shortestBeautifulSubstring(const std::string& s, int k) {
        for (int length = k; length <= std::ssize(s); ++length) {
            std::string best;
            for (int i = 0; i + length <= std::ssize(s); ++i) {
                std::string t = s.substr(i, length);
                if (std::count(t.begin(), t.end(), '1') == k && (best.empty() || t < best)) best = t;
            }
            if (!best.empty()) return best;
        }
        return "";
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(s, k) {
  A.step(`Test all substrings, starting with length ${k}.`, A.chars('s', s)); for (let n = k; n <= s.length; n++) { const T = [...Array(s.length - n + 1).keys()].map(i => s.slice(i, i + n)), g = T.filter(t => [...t].filter(c => c === '1').length === k), b = g.sort()[0]; A.step(`Length ${n}: ${b ? `${g.length} substring${g.length > 1 ? 's' : ''} with ${k} ones` : 'no hit'}.`, A.arr('substrings', T, { noIdx: true, hl: Object.fromEntries(T.map((t, i) => [i, t === b ? 'ok' : ''])) })); if (b) { A.step(`Shortest: "${b}".`, A.text('Result', b, 'ok')); return; } } A.step('There is none.', A.text('Result', '""', 'bad'));
}
A.scenario('Alphabetical order decides', '"100011001", k = 3', () => run('100011001', 3));
""",
        ),
        dict(
            name='Window from one to one',
            idea='A shortest substring begins and ends with a 1, so for each end there is only one candidate.',
            approach=r"""
**Shrink as far as possible.** Add a character on the right. While there are more than `k` ones or the window begins with 0, remove on the left. If it has exactly `k` ones, compare it with the best: first by length, then alphabetically.

* Time: **O(n²)** — `n` windows, each compared or copied in O(n).
* Space: **O(n)** — the best substring.
""",
            code=r"""
class ShortestBeautifulSubstring {
public:
    std::string shortestBeautifulSubstring(const std::string& s, int k) {
        std::string best = "";
        for (int l = 0, r = 0, ones = 0; r < std::ssize(s); ++r) {
            ones += s[r] - '0';
            while (ones > k || (l < r && s[l] == '0')) ones -= s[l++] - '0';
            if (ones < k) continue;
            std::string t = s.substr(l, r + 1 - l);
            if (best.empty() || std::ssize(t) < std::ssize(best) ||
                (std::ssize(t) == std::ssize(best) && t.compare(best) < 0))
                best = t;
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  let b = '', l = 0, o = 0; A.step(`Look for the shortest window with ${k} one${k > 1 ? 's' : ''}.`, A.chars('s', s)); for (let r = 0; r < s.length; r++) { o += +s[r]; while (o > k || (l < r && s[l] === '0')) o -= +s[l++]; const t = s.slice(l, r + 1); let m = `${o} one${o === 1 ? '' : 's'}`; if (o === k) { const w = !b || t.length < b.length || (t.length === b.length && t < b); m = `"${t}" ${w ? 'is the new best' : 'is not better'}`; if (w) b = t; } A.step(`Add ${s[r]}: ${m}.`, A.chars('s', s, { range: [l, r], hl: { [r]: o === k ? 'ok' : 'cur' } }), A.vars({ ones: o, best: b || '–' })); } A.step(b ? `Shortest: "${b}".` : 'There is none.', A.text('Result', b || '""', b ? 'ok' : 'bad'));
}
A.scenario('Alphabetical order decides', '"100011001", k = 3', () => run('100011001', 3));
A.scenario('Too few ones', '"0100", k = 2', () => run('0100', 2));
""",
        ),
    ],
)
