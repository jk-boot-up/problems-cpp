"""1405. Longest Happy String"""

PROBLEM = dict(
    num=1405,
    slug='longest-happy-string',
    title='Longest Happy String',
    diff='Medium',
    topic='Greedy',
    spec=r"""
A string is **happy** if it uses only `'a'`, `'b'`, `'c'`, never contains `"aaa"`, `"bbb"` or `"ccc"`, and uses at most `a`, `b`, `c`
copies of each letter. Return any longest happy string (`""` if none).

**Example**
```
a = 1, b = 1, c = 7 → "ccaccbcc"  (length 8)
a = 7, b = 1, c = 0 → "aabaa"     (length 5)
```

**Constraints**
* `0 <= a, b, c <= 100`, `a + b + c > 0`
""",
    test=r"""
static LongestHappyString solution;

static void check(int a, int b, int c, int expectedLength) {
    std::string s = solution.longestDiverseString(a, b, c);
    expectEqual(expectedLength, std::ssize(s));
    for (const char* triple : {"aaa", "bbb", "ccc"}) expectTrue(s.find(triple) == std::string::npos);
    expectTrue(std::count(s.begin(), s.end(), 'a') <= a);
    expectTrue(std::count(s.begin(), s.end(), 'b') <= b);
    expectTrue(std::count(s.begin(), s.end(), 'c') <= c);
}

TEST(examples) {
    check(1, 1, 7, 8);
    check(7, 1, 0, 5);
    check(2, 2, 1, 5);
    check(0, 0, 5, 2);
    check(4, 4, 4, 12);
}
""",
    versions=[
        dict(
            name='Heap of letters',
            idea='Take the most frequent letter from a heap, or the second one if necessary.',
            approach=r"""
**Greedy with a priority queue.** If the most frequent letter would be the third equal one in a row, use the next letter of the heap instead. This version also works for more than three letters.

* Time: **O(a + b + c)** — one letter per step; the heap has at most three entries.
* Space: **O(1)** — the heap, besides the result.
""",
            code=r"""
class LongestHappyString {
public:
    std::string longestDiverseString(int a, int b, int c) {
        auto heapOrder = [](const std::vector<int>& x, const std::vector<int>& y) { return y[1] > x[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<int> counts = {a, b, c};
        for (int i = 0; i < 3; ++i)
            if (counts[i] > 0) heap.push({'a' + i, counts[i]});
        std::string out;
        while (!heap.empty()) {
            std::vector<int> most = heap.top();
            heap.pop();
            int n = std::ssize(out);
            if (n >= 2 && out[n - 1] == most[0] && out[n - 2] == most[0]) {
                if (heap.empty()) break;
                std::vector<int> second = heap.top();
                heap.pop();
                heap.push(most);
                most = std::move(second);
            }
            out += static_cast<char>(most[0]);
            if (--most[1] > 0) heap.push(most);
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, b, c) {
  let H = [['a', a], ['b', b], ['c', c]].filter(x => x[1]), o = ''; const V = () => A.arr('heap', H.map(x => `${x[0]}: ${x[1]}`), { noIdx: true }); const srt = () => H.sort((x, y) => y[1] - x[1]); srt(); A.step('The most frequent letter is on top.', V()); while (H.length) { let m = H.shift(), t = ''; if (o.length > 1 && o.at(-1) === m[0] && o.at(-2) === m[0]) { if (!H.length) { A.step(`Only ${m[0]} is left, but it would be the third in a row.`, A.chars('text', o, { hl: { [o.length - 1]: 'bad', [o.length - 2]: 'bad' } })); break; } const s = H.shift(); H.push(m); t = `${m[0]} would be the third in a row, so take ${s[0]}`; m = s; } o += m[0]; if (--m[1]) H.push(m); srt(); A.step(`${t || `Take ${m[0]}`}.`, A.chars('text', o, { hl: { [o.length - 1]: t ? 'alt' : 'ok' } }), V()); } A.step(`"${o}".`, A.text('Result', `"${o}"`, 'ok'));
}
A.scenario('One large count', 'a = 1, b = 1, c = 7', () => run(1, 1, 7));
A.scenario('Two letters', 'a = 4, b = 2, c = 0', () => run(4, 2, 0));
""",
        ),
        dict(
            name='Greedy by remaining count',
            idea='Always append the letter with the most copies left, unless that would make three in a row; then use the next one.',
            approach=r"""
**Spend the biggest pile.** Repeatedly try the letters from most to fewest remaining copies. Append the first one that would not create
three equal letters in a row. Stop when nothing can be appended. Using the largest pile whenever allowed keeps the others available as
separators for as long as possible.

* Time: **O(a + b + c)** — one letter per round (sorting three items is constant).
* Space: **O(1)** — besides the output.
""",
            code=r"""
class LongestHappyString {
public:
    std::string longestDiverseString(int a, int b, int c) {
        std::vector<int> left = {a, b, c};
        std::string sb;
        while (true) {
            std::vector<int> order = {0, 1, 2};
            std::stable_sort(order.begin(), order.end(), [&](int x, int y) { return left[y] < left[x]; });
            bool placed = false;
            for (int i : order) {
                if (left[i] == 0) break;
                char ch = static_cast<char>('a' + i);
                int n = std::ssize(sb);
                if (n >= 2 && sb[n - 1] == ch && sb[n - 2] == ch) continue;
                sb += ch;
                --left[i];
                placed = true;
                break;
            }
            if (!placed) return sb;
        }
    }
};
""",
            trace=r"""
function run(a, b, c) {
  const left = { a, b, c }; let s = '';
  A.step('Each round, use the letter with the most copies left, unless it would make three in a row.', A.map('copies left', left), A.chars('string', ' '));
  while (true) {
    const order = Object.keys(left).sort((x, y) => left[y] - left[x]); let used = null, skipped = null;
    for (const ch of order) { if (!left[ch]) break; if (s.endsWith(ch + ch)) { skipped = ch; continue; } used = ch; break; }
    if (!used) { A.step(skipped ? `Only '${skipped}' is left, and it would make three in a row. Stop.` : 'No letters are left. Stop.', A.map('copies left', left), A.chars('string', s || ' ')); break; }
    s += used; left[used]--;
    A.step(skipped ? `'${skipped}' would make three in a row; use '${used}' instead.` : `Use '${used}', the largest pile.`, A.map('copies left', left), A.chars('string', s, { hl: { [s.length - 1]: skipped ? 'alt' : 'ok' } }));
  }
  A.step(`Happy string of length ${s.length}: "${s}".`, A.text('Result', s, 'ok'));
}
A.scenario('One big pile', 'a = 1, b = 1, c = 7', () => run(1, 1, 7));
""",
        ),
    ],
)
