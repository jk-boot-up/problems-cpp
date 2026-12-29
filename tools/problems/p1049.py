"""1049. Last Stone Weight II"""

PROBLEM = dict(
    num=1049,
    slug='last-stone-weight-ii',
    title='Last Stone Weight II',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Smash two stones: equal ones vanish, otherwise a stone with the difference remains. Return the smallest possible weight of the last stone (0 if none is left).

**Example**
```
[2,7,4,1,8,1]    → 1
[31,26,33,21,40] → 5
```

**Constraints**
* `1 <= stones.length <= 30`, `1 <= stones[i] <= 100`
""",
    test=r"""
static LastStoneWeight solution;

TEST(examples) {
    expectEqual(1, solution.lastStoneWeightII({2, 7, 4, 1, 8, 1}));
    expectEqual(5, solution.lastStoneWeightII({31, 26, 33, 21, 40}));
    expectEqual(3, solution.lastStoneWeightII({3}));
    expectEqual(0, solution.lastStoneWeightII({4, 4}));
}
""",
    versions=[
        dict(
            name='Try all signs',
            idea='Put each stone into the first or the second group.',
            approach=r"""
**Recursion over the difference.** For each stone, add it to or subtract it from the difference so far. By symmetry, one can work with absolute values.

* Time: **O(2^n)** — two choices per stone.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class LastStoneWeight {
public:
    int lastStoneWeightII(const std::vector<int>& stones) { return smallest(stones, 0, 0); }

private:
    int smallest(const std::vector<int>& stones, int i, int difference) {
        if (i == std::ssize(stones)) return difference;
        return std::min(smallest(stones, i + 1, difference + stones[i]),
                        smallest(stones, i + 1, std::abs(difference - stones[i])));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  let b = Infinity; const S = []; A.step('Give every stone a plus or a minus.', A.arr('stones', a)); (function f(i, d) { if (i === a.length) { const w = d < b; b = Math.min(b, d); A.step(`${S.map((s, k) => `${s} ${a[k]}`).join(' ').replace(/^\+ /, '')} gives ${d}${w ? ', best so far' : ''}.`, A.arr('stones', a, { hl: Object.fromEntries(S.map((s, k) => [k, s === '+' ? 'ok' : 'alt'])) }), A.vars({ best: b })); return; } S.push('+'); f(i + 1, d + a[i]); S.pop(); if (i) { S.push('−'); f(i + 1, Math.abs(d - a[i])); S.pop(); } })(0, 0); A.step(`Last stone: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('No perfect division', '[9,5,3,2]', () => run([9, 5, 3, 2]));
""",
        ),
        dict(
            name='Subset sums up to half',
            idea='Every order of smashing gives each stone a plus or a minus, so divide the stones into two groups as equal as possible.',
            approach=r"""
**Partition problem.** The last weight is the difference of two groups of stones, and any division can be reached. Find the largest subset sum `s` that is at most half of the total; the answer is `total - 2s`. The table marks reachable sums and is updated from high to low, so that each stone is used once.

* Time: **O(n · W)** — `W` is half of the total weight.
* Space: **O(W)** — the reachable sums.
""",
            code=r"""
class LastStoneWeight {
public:
    int lastStoneWeightII(const std::vector<int>& stones) {
        int total = 0;
        for (int s : stones) total += s;
        std::vector<bool> reachable(total / 2 + 1);
        reachable[0] = true;
        for (int s : stones)
            for (int sum = total / 2; sum >= s; --sum) reachable[sum] = reachable[sum] || reachable[sum - s];
        int half = total / 2;
        while (!reachable[half]) --half;
        return total - 2 * half;
    }
};
""",
            trace=r"""
function run(a) {
  const t = a.reduce((x, y) => x + y), H = t >> 1, r = new Array(H + 1).fill(0); r[0] = 1; const V = h => A.arr('reachable sums', r.map((x, i) => (x ? i : '')), { hl: h }); A.step(`Total ${t}. Look for a group with a sum close to ${t / 2}.`, A.arr('stones', a), V({ 0: 'ok' })); a.forEach((s, k) => { const h = {}; for (let x = H; x >= s; x--) if (r[x - s] && !r[x]) { r[x] = 1; h[x] = 'ok'; } A.step(`Add stone ${s}: ${Object.keys(h).length} new sum${Object.keys(h).length === 1 ? '' : 's'}.`, A.arr('stones', a, { hl: { [k]: 'cur' } }), V(h)); }); let b = H; while (!r[b]) b--; A.step(`The best group weighs ${b}, the other one ${t - b}.`, V({ [b]: 'ok' })); A.step(`Last stone: ${t} − 2 × ${b} = ${t - 2 * b}.`, A.text('Result', t - 2 * b, 'ok'));
}
A.scenario('Six stones', '[2,7,4,1,8,1]', () => run([2, 7, 4, 1, 8, 1]));
A.scenario('No perfect division', '[5,9,3,2]', () => run([5, 9, 3, 2]));
""",
        ),
    ],
)
