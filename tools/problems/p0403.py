"""403. Frog Jump"""

PROBLEM = dict(
    num=403,
    slug='frog-jump',
    title='Frog Jump',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Stones lie at increasing positions, the first at 0. The first jump must be 1 unit. After a jump of `k` units, the next one must be `k - 1`, `k` or `k + 1` units forward, landing on a stone. Return whether the frog can reach the last stone.

**Example**
```
[0,1,3,5,6,8,12,17]  → true
[0,1,2,3,4,8,9,11]   → false
```

**Constraints**
* `2 <= stones.length <= 2000`
""",
    test=r"""
static FrogJump solution;

TEST(examples) {
    expectTrue(solution.canCross({0, 1, 3, 5, 6, 8, 12, 17}));
    expectFalse(solution.canCross({0, 1, 2, 3, 4, 8, 9, 11}));
    expectFalse(solution.canCross({0, 2}));
    expectTrue(solution.canCross({0, 1}));
    expectFalse(solution.canCross({0, 1, 3, 6, 10, 13, 15, 18, 2000000000}));
}
""",
    versions=[
        dict(
            name='Plain recursion',
            idea='Try the three next jumps from each stone, depth first.',
            approach=r"""
**Backtracking.** `cross(position, k)` succeeds if it is the last stone or one of the three next jumps leads to success. The same `(stone, k)` can be tried many times.

* Time: **O(3^n)** — three choices per stone.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class FrogJump {
public:
    bool canCross(const std::vector<int>& stones) { return cross(stones, 0, 0); }

private:
    bool cross(const std::vector<int>& stones, int i, int k) {
        if (i == std::ssize(stones) - 1) return true;
        for (int next = std::max(1, k - 1); next <= k + 1; ++next) {
            auto at = std::lower_bound(stones.begin() + i + 1, stones.end(), stones[i] + next);
            if (at == stones.end() || *at != stones[i] + next) continue;  // no stone at that distance
            if (cross(stones, static_cast<int>(at - stones.begin()), next)) return true;
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(s) {
  const path = [0]; let calls = 0; A.step('Try jumps from the shortest to the longest and go back when stuck.', A.arr('stones', s, { hl: { 0: 'cur' } }));
  const f = (i, k) => { calls++; if (i === s.length - 1) return true; let any = false; for (let n = Math.max(1, k - 1); n <= k + 1; n++) { const j = s.indexOf(s[i] + n); if (j <= i) continue; any = true; path.push(j); A.step(`Jump ${n} from ${s[i]} to ${s[j]}.`, A.arr('stones', s, { hl: { ...Object.fromEntries(path.map(p => [p, 'sel'])), [j]: 'cur' } }), A.vars({ calls })); if (f(j, n)) return true; path.pop(); } A.step(any ? `Every jump from ${s[i]} failed: go back.` : `After a jump of ${k}, no stone can be reached from ${s[i]}: go back.`, A.arr('stones', s, { hl: { ...Object.fromEntries(path.map(p => [p, 'sel'])), [i]: 'bad' } }), A.vars({ calls })); return false; };
  const r = f(0, 0); A.step(r ? 'Reached the last stone.' : 'All ways fail.', A.text('Result', r, r ? 'ok' : 'bad'));
}
A.scenario('It works', '[0,1,3,5,6,8,12,17]', () => run([0, 1, 3, 5, 6, 8, 12, 17]));
""",
        ),
        dict(
            name='Set of jump lengths per stone',
            idea='At each stone collect the jump lengths that can arrive there, and pass on k − 1, k and k + 1.',
            approach=r"""
**Reachable (stone, jump) pairs.** `jumps[i]` holds the lengths of jumps that can land on stone `i`. From each, try the three next lengths and look up whether a stone lies at the landing position. A map from position to index makes this O(1). The
jump into stone `i` is at most `i`, so there are at most n² pairs.

* Time: **O(n²)** — all pairs, three options each.
* Space: **O(n²)** — the sets.
""",
            code=r"""
class FrogJump {
public:
    bool canCross(const std::vector<int>& stones) {
        int n = std::ssize(stones);
        MyHashMap<int, int> index;
        for (int i = 0; i < n; ++i) index[stones[i]] = i;
        std::vector<std::vector<bool>> lands(n,
                                             std::vector<bool>(n + 1));  // lands[i][k]: a jump of k can land on stone i
        lands[0][0] = true;
        for (int i = 0; i < n; ++i) {
            for (int k = 0; k <= i; ++k) {
                if (!lands[i][k]) continue;
                for (int next = std::max(1, k - 1); next <= k + 1; ++next) {
                    std::optional<int> j = index.get(stones[i] + next);
                    if (j.has_value()) lands[*j][next] = true;
                }
            }
        }
        for (bool b : lands[n - 1])
            if (b) return true;
        return false;
    }
};
""",
            trace=r"""
function run(s) {
  const J = s.map(() => new Set()); J[0].add(0); const V = hl => [A.arr('stones', s, { hl }), A.map('jumps that land here', Object.fromEntries(s.map((x, i) => [`stone ${x}`, [...J[i]]])))]; A.step('Start on stone 0; the first jump is 1.', V({ 0: 'cur' }));
  s.forEach((x, i) => { if (!J[i].size) { if (i) A.step(`Stone ${x} cannot be reached.`, V({ [i]: 'bad' })); return; } if (i === s.length - 1) return; const hl = { [i]: 'cur' }, to = []; for (const k of J[i]) for (let n = Math.max(1, k - 1); n <= k + 1; n++) { const j = s.indexOf(x + n); if (j > 0) { J[j].add(n); hl[j] = 'ok'; if (!to.includes(`${s[j]} (jump ${n})`)) to.push(`${s[j]} (jump ${n})`); } } A.step(`From stone ${x} the frog can reach ${to.join(', ') || 'nothing'}.`, V(hl)); });
  const ok = J.at(-1).size > 0; A.step(ok ? 'The last stone can be reached.' : 'The last stone cannot be reached.', A.text('Result', ok, ok ? 'ok' : 'bad'));
}
A.scenario('It works', '[0,1,3,5,6,8,12,17]', () => run([0, 1, 3, 5, 6, 8, 12, 17]));
A.scenario('Gap too wide', '[0,1,2,3,4,8,9,11]', () => run([0, 1, 2, 3, 4, 8, 9, 11]));
""",
        ),
    ],
)
