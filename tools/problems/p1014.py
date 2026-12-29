"""1014. Best Sightseeing Pair"""

PROBLEM = dict(
    num=1014,
    slug='best-sightseeing-pair',
    title='Best Sightseeing Pair',
    diff='Medium',
    topic='1D DP',
    spec=r"""
The score of `i < j` is `values[i] + values[j] + i - j`. Return the largest score.

**Example**
```
[8,1,5,2,6] → 11   (8 + 5 + 0 - 2)
[1,2]       → 2
```

**Constraints**
* `2 <= values.length <= 5 * 10^4`
""",
    test=r"""
static BestSightseeingPair solution;

TEST(examples) {
    expectEqual(11, solution.maxScoreSightseeingPair({8, 1, 5, 2, 6}));
    expectEqual(2, solution.maxScoreSightseeingPair({1, 2}));
    expectEqual(13, solution.maxScoreSightseeingPair({1, 3, 5, 9, 5}));
}
""",
    versions=[
        dict(
            name='Score all pairs',
            idea='Compute the score for every pair.',
            approach=r"""
**Brute force.** Two loops over all `i < j`.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class BestSightseeingPair {
public:
    int maxScoreSightseeingPair(const std::vector<int>& values) {
        int best = 0;
        for (int i = 0; i < std::ssize(values); ++i)
            for (int j = i + 1; j < std::ssize(values); ++j) best = std::max(best, values[i] + values[j] + i - j);
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(v) {
  let b = 0; A.step('Try all pairs.', A.arr('values', v)); for (let i = 0; i + 1 < v.length; i++) { const s = v.map((x, j) => (j > i ? v[i] + x + i - j : '')), m = Math.max(...s.slice(i + 1)); b = Math.max(b, m); A.step(`With ${v[i]} on the left, the best score is ${m}.`, A.arr('values', v, { hl: { [i]: 'cur' } }), A.arr('score with the right spot', s, { hl: { [s.indexOf(m)]: 'ok' } }), A.vars({ best: b })); } A.step(`Best score: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('The first spot is best', '[8,1,5,2,6]', () => run([8, 1, 5, 2, 6]));
""",
        ),
        dict(
            name='Keep the best left spot',
            idea='Split the score into a left part values[i] + i and a right part values[j] - j.',
            approach=r"""
**One pass.** For every `j`, the best partner is the one with the largest `values[i] + i` before it. Keep this maximum while going through the array.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BestSightseeingPair {
public:
    int maxScoreSightseeingPair(const std::vector<int>& values) {
        int left = values[0], best = 0;
        for (int j = 1; j < std::ssize(values); ++j) {
            best = std::max(best, left + values[j] - j);
            left = std::max(left, values[j] + j);
        }
        return best;
    }
};
""",
            trace=r"""
function run(v) {
  let l = v[0], p = 0, b = 0; A.step('Left part: value plus index.', A.arr('values', v), A.vars({ 'best left': l })); for (let j = 1; j < v.length; j++) { const s = l + v[j] - j, w = s > b, q = p; b = Math.max(b, s); const n = v[j] + j > l; if (n) { l = v[j] + j; p = j; } A.step(`Spot ${j}: ${s - v[j] + j} + (${v[j]} − ${j}) = ${s}${w ? ', best so far' : ''}.${n ? ` ${v[j]} + ${j} = ${l} is the new best left part.` : ''}`, A.arr('values', v, { hl: { [q]: 'sel', [j]: w ? 'ok' : 'cur' } }), A.vars({ 'best left': l, best: b })); } A.step(`Best score: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('The first spot is best', '[8,1,5,2,6]', () => run([8, 1, 5, 2, 6]));
A.scenario('The left spot changes', '[1,3,5,9,5]', () => run([1, 3, 5, 9, 5]));
""",
        ),
    ],
)
