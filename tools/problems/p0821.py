"""821. Shortest Distance to a Character"""

PROBLEM = dict(
    num=821,
    slug='shortest-distance-to-a-character',
    title='Shortest Distance to a Character',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
For each index of `s`, return the distance to the closest occurrence of the character `c`, which occurs at least once.

**Example**
```
"loveleetcode", 'e' → [3,2,1,0,1,0,0,1,2,2,1,0]
"aaab", 'b'         → [3,2,1,0]
```

**Constraints**
* `1 <= s.length <= 10^4`
""",
    test=r"""
static DistanceToCharacter solution;

TEST(examples) {
    expectEqual({3, 2, 1, 0, 1, 0, 0, 1, 2, 2, 1, 0}, solution.shortestToChar("loveleetcode", 'e'));
    expectEqual({3, 2, 1, 0}, solution.shortestToChar("aaab", 'b'));
    expectEqual({0, 1, 2}, solution.shortestToChar("bca", 'b'));
}
""",
    versions=[
        dict(
            name='Search from each index',
            idea='Go outwards from every index until the character appears.',
            approach=r"""
**Brute force.** Check distance 0, 1, 2, … on both sides.

* Time: **O(n²)** — up to `n` steps per index.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class DistanceToCharacter {
public:
    std::vector<int> shortestToChar(const std::string& s, char c) {
        int n = std::ssize(s);
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            int d = 0;
            while (!((i - d >= 0 && s[i - d] == c) || (i + d < n && s[i + d] == c))) ++d;
            out[i] = d;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, c) {
  const n = s.length, R = new Array(n).fill(''); A.step(`Search ${c} from each index.`, A.chars('s', s)); for (let i = 0; i < n; i++) { let d = 0; while (s[i - d] !== c && s[i + d] !== c) d++; R[i] = d; const j = s[i - d] === c ? i - d : i + d; A.step(`Index ${i}: found after ${d} step${d === 1 ? '' : 's'}.`, A.chars('s', s, { range: [Math.max(0, i - d), Math.min(n - 1, i + d)], hl: { [i]: 'cur', [j]: 'ok' } }), A.arr('distance', R, { hl: { [i]: 'ok' } })); } A.step('All distances.', A.arr('Result', R));
}
A.scenario('Several occurrences', '"loveleet", e', () => run('loveleet', 'e'));
""",
        ),
        dict(
            name='Two passes',
            idea='The closest occurrence is either the last one on the left or the next one on the right.',
            approach=r"""
**Left to right, then back.** The first pass stores the distance to the last occurrence seen. The second pass does the same from the right and keeps the smaller value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class DistanceToCharacter {
public:
    std::vector<int> shortestToChar(const std::string& s, char c) {
        int n = std::ssize(s), last = -n;
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            if (s[i] == c) last = i;
            out[i] = i - last;
        }
        last = 2 * n;
        for (int i = n - 1; i >= 0; --i) {
            if (s[i] == c) last = i;
            out[i] = std::min(out[i], last - i);
        }
        return out;
    }
};
""",
            trace=r"""
function run(s, c) {
  const n = s.length, R = new Array(n).fill(''), D = new Array(n).fill(Infinity); A.step(`Distances to the closest ${c}.`, A.chars('s', s, { hl: Object.fromEntries([...s].flatMap((x, i) => (x === c ? [[i, 'alt']] : []))) })); let l = -Infinity; const V = i => [A.chars('s', s, { hl: { [Math.abs(l) === Infinity ? -1 : l]: 'ok', [i]: 'cur' } }), A.arr('distance', R, { hl: { [i]: 'cur' } })]; for (let i = 0; i < n; i++) { if (s[i] === c) l = i; D[i] = i - l; R[i] = D[i] === Infinity ? '∞' : D[i]; A.step(`Index ${i}, looking left: ${R[i]}.`, V(i)); } l = Infinity; for (let i = n - 1; i >= 0; i--) { if (s[i] === c) l = i; const o = l - i < D[i]; D[i] = Math.min(D[i], l - i); R[i] = D[i] === Infinity ? '∞' : D[i]; A.step(`Index ${i}, looking right: ${o ? `${l - i} is closer` : 'no improvement'}.`, V(i)); } A.step('All distances.', A.arr('Result', R));
}
A.scenario('Several occurrences', '"loveleet", e', () => run('loveleet', 'e'));
A.scenario('Only at the end', '"aaab", b', () => run('aaab', 'b'));
""",
        ),
    ],
)
