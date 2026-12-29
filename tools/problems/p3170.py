"""3170. Lexicographically Minimum String After Removing Stars"""

PROBLEM = dict(
    num=3170,
    slug='lexicographically-minimum-string-after-removing-stars',
    title='Lexicographically Minimum String After Removing Stars',
    diff='Medium',
    topic='Greedy',
    spec=r"""
Each `*` removes itself and one smallest letter to its left. Choose the letters so that the remaining string is lexicographically smallest, and return it.

**Example**
```
"aaba*" → "aab"
"abc"   → "abc"
```

**Constraints**
* `1 <= s.length <= 10^5`; all stars can be removed
""",
    test=r"""
static ClearStars solution;

TEST(examples) {
    expectEqual("aab", solution.clearStars("aaba*"));
    expectEqual("abc", solution.clearStars("abc"));
    expectEqual("", solution.clearStars("de**"));
    expectEqual("bcd", solution.clearStars("bacda**"));
}
""",
    versions=[
        dict(
            name='Search to the left',
            idea='For each star, scan all letters before it.',
            approach=r"""
**Simulation.** Walk left from the star and remember the smallest letter; with a strict comparison, the rightmost copy wins.

* Time: **O(n²)** — a scan per star.
* Space: **O(n)** — the character array.
""",
            code=r"""
class ClearStars {
public:
    std::string clearStars(const std::string& s) {
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != '*') continue;
            int best = -1;
            for (int j = i - 1; j >= 0; --j)
                if (a[j] != '*' && (best < 0 || a[j] < a[best])) best = j;
            a[best] = '*';
        }
        return replaceAll(a, "*", "");
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s) {
  const a = [...s], D = {}; A.step('Go to the first star.', A.chars('s', a)); a.forEach((c, i) => { if (c !== '*') return; let b = -1; for (let j = i - 1; j >= 0; j--) if (!D[j] && (b < 0 || a[j] < a[b])) { b = j; A.step(`Going left: ${a[j]} at position ${j} is the smallest so far.`, A.chars('s', a, { hl: { ...D, [i]: 'cur', [j]: 'alt' } })); } D[i] = D[b] = 'bad'; A.step(`Remove the star and ${a[b]} at position ${b}.`, A.chars('s', a, { hl: D })); }); const r = a.filter((_, i) => !D[i]).join(''); A.step(`Remaining: "${r}".`, A.text('Result', r || '(empty)', 'ok'));
}
A.scenario('Two stars', '"bacda**"', () => run('bacda**'));
""",
        ),
        dict(
            name='One stack per letter',
            idea='A star removes the last occurrence of the smallest letter before it.',
            approach=r"""
**Rightmost copy.** If the smallest letter occurs several times, remove the last one: small letters at the front are worth more. Keep a stack of positions for each of the 26 letters; for a star, find the first non-empty stack and delete its top position.

* Time: **O(26 · n)** — up to 26 stacks are checked per star.
* Space: **O(n)** — the positions.
""",
            code=r"""
class ClearStars {
public:
    std::string clearStars(const std::string& s) {
        std::vector<std::deque<int>> places;
        for (int i = 0; i < 26; ++i) places.emplace_back();
        std::string a = s;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] != '*') {
                places[a[i] - 'a'].push_front(i);
                continue;
            }
            int smallest = 0;
            while (places[smallest].empty()) ++smallest;
            const int front = places[smallest].front();
            places[smallest].pop_front();
            a[front] = '*';
        }
        return replaceAll(a, "*", "");
    }
};
""",
            trace=r"""
function run(s) {
  const a = [...s], P = {}, D = {}; const V = h => [A.chars('s', a, { hl: { ...D, ...h } }), A.map('positions', Object.fromEntries(Object.entries(P).sort().filter(e => e[1].length).map(([k, v]) => [k, v.join(', ')])))]; A.step('Store the positions of each letter.', V({})); a.forEach((c, i) => { if (c !== '*') { (P[c] ||= []).push(i); A.step(`Letter ${c} at position ${i}.`, V({ [i]: 'cur' })); return; } const k = Object.keys(P).filter(x => P[x].length).sort()[0], p = P[k].pop(); D[i] = 'bad'; D[p] = 'bad'; A.step(`The star removes the last ${k}, at position ${p}.`, V({ [i]: 'cur' })); }); const r = a.filter((_, i) => !D[i]).join(''); A.step(`Remaining: "${r}".`, A.text('Result', r || '(empty)', 'ok'));
}
A.scenario('Last copy of a', '"aaba*"', () => run('aaba*'));
A.scenario('Two stars', '"bacda**"', () => run('bacda**'));
""",
        ),
    ],
)
