"""1743. Restore the Array From Adjacent Pairs"""

PROBLEM = dict(
    num=1743,
    slug='restore-the-array-from-adjacent-pairs',
    title='Restore the Array From Adjacent Pairs',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Every pair of neighbours of a forgotten array of `n` unique numbers is given in `adjacentPairs`, in any order and direction. Return the array (either direction is accepted).

**Example**
```
[[2,1],[3,4],[3,2]]     → [1,2,3,4]
[[4,-2],[1,4],[-3,1]]   → [-2,4,1,-3]
```

**Constraints**
* `2 <= n <= 10^5`
""",
    test=r"""
static RestoreArrayFromPairs solution;

static void check(const std::vector<int>& expected) {
    std::vector<std::vector<int>> pairs;
    for (int i = 1; i < std::ssize(expected); ++i) {
        if (i % 2 == 0) pairs.push_back({expected[i], expected[i - 1]});
        else pairs.push_back({expected[i - 1], expected[i]});
    }
    std::shuffle(pairs.begin(), pairs.end(), std::mt19937(7));
    std::vector<int> got = solution.restoreArray(pairs);
    if (got[0] != expected[0]) std::reverse(got.begin(), got.end());  // both directions are correct
    expectEqual(expected, got);
}

TEST(examples) {
    check({1, 2, 3, 4});
    check({-2, 4, 1, -3});
    check({100000, -100000});
    check({5, 9, -1, 0, 7, 3, 12});
}
""",
    versions=[
        dict(
            name='Grow the chain from the middle',
            idea='Start with any pair and keep searching for a pair that continues one of the two ends.',
            approach=r"""
**Join pairs.** Put the first pair in a deque. Again and again look through the unused pairs for one that shares a number with either end and attach the other number there.

* Time: **O(n²)** — each round may scan all pairs to attach a few.
* Space: **O(n)** — the deque.
""",
            code=r"""
class RestoreArrayFromPairs {
public:
    std::vector<int> restoreArray(const std::vector<std::vector<int>>& adjacentPairs) {
        std::deque<int> chain(adjacentPairs[0].begin(), adjacentPairs[0].end());
        std::vector<bool> used(adjacentPairs.size());
        used[0] = true;
        while (chain.size() <= adjacentPairs.size()) {
            for (int i = 1; i < std::ssize(adjacentPairs); ++i) {
                if (used[i]) continue;
                int a = adjacentPairs[i][0], b = adjacentPairs[i][1];
                used[i] = true;
                if (chain.front() == a) chain.push_front(b);
                else if (chain.front() == b) chain.push_front(a);
                else if (chain.back() == a) chain.push_back(b);
                else if (chain.back() == b) chain.push_back(a);
                else used[i] = false;
            }
        }
        return {chain.begin(), chain.end()};
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P) {
  const L = P.map(p => p.join(',')), u = new Set([0]); let c = [...P[0]]; A.step('Start with the first pair.', A.arr('pairs', L, { hl: { 0: 'sel' } }), A.arr('chain', c));
  while (c.length <= P.length) for (let i = 1; i < P.length; i++) { if (u.has(i)) continue; const [a, b] = P[i]; let w = 'ok'; if (c[0] === a) c.unshift(b); else if (c[0] === b) c.unshift(a); else if (c.at(-1) === a) c.push(b); else if (c.at(-1) === b) c.push(a); else w = 'bad'; if (w === 'ok') u.add(i); A.step(w === 'ok' ? `Pair ${L[i]} continues the chain.` : `Pair ${L[i]} touches neither end yet.`, A.arr('pairs', L, { hl: { ...Object.fromEntries([...u].map(x => [x, 'sel'])), [i]: w } }), A.arr('chain', c)); }
  A.step('All pairs are used.', A.arr('Result', c));
}
A.scenario('Two rounds needed', '4 pairs', () => run([[2, 1], [4, 5], [3, 4], [3, 2]]));
""",
        ),
        dict(
            name='Walk from an end',
            idea='The numbers form a chain; the two ends appear in only one pair, so start there and follow neighbours.',
            approach=r"""
**Follow the chain.** Map each number to its neighbours. A number with a single neighbour is an end. From there, the next number is always the neighbour that is not the one we came from.

* Time: **O(n)** — build the map and walk once.
* Space: **O(n)** — the map.
""",
            code=r"""
class RestoreArrayFromPairs {
public:
    std::vector<int> restoreArray(const std::vector<std::vector<int>>& adjacentPairs) {
        MyHashMap<int, std::vector<int>> next;
        for (const std::vector<int>& p : adjacentPairs) {
            next[p[0]].push_back(p[1]);
            next[p[1]].push_back(p[0]);
        }
        std::vector<int> out(adjacentPairs.size() + 1);
        for (const auto& e : next) {
            if (e.value.size() == 1) out[0] = e.key;  // an end of the array has one neighbour
        }
        out[1] = next.at(out[0]).front();
        for (int i = 2; i < std::ssize(out); ++i) {
            const std::vector<int>& both = next.at(out[i - 1]);
            out[i] = both.front() == out[i - 2] ? both.back() : both.front();
        }
        return out;
    }
};
""",
            trace=r"""
function run(P) {
  const m = {}; const show = () => A.map('neighbours', Object.fromEntries(Object.entries(m).map(([k, v]) => [k, v.slice()]))); A.step('Collect the neighbours of each number.', A.arr('pairs', P.map(p => p.join(','))));
  P.forEach(([a, b], i) => { (m[a] ||= []).push(b); (m[b] ||= []).push(a); A.step(`${a} and ${b} are neighbours.`, A.arr('pairs', P.map(p => p.join(',')), { hl: { [i]: 'cur' } }), show()); });
  let cur = P.flat().find(x => m[x].length === 1), prev = null; const out = [cur]; A.step(`${cur} has only one neighbour, so it is an end.`, show(), A.arr('array', out, { hl: { 0: 'ok' } }));
  while (out.length <= P.length) { const n = m[cur].find(x => x !== prev); A.step(`After ${cur} comes ${n}${prev === null ? '' : `, because we came from ${prev}`}.`, show(), A.arr('array', [...out, n], { hl: { [out.length]: 'cur' } })); out.push(n); prev = cur; cur = n; }
  A.step('The array is restored.', A.arr('Result', out));
}
A.scenario('Four numbers', '[[2,1],[3,4],[3,2]]', () => run([[2, 1], [3, 4], [3, 2]]));
A.scenario('Negative numbers', '[[4,-2],[1,4],[-3,1]]', () => run([[4, -2], [1, 4], [-3, 1]]));
""",
        ),
    ],
)
