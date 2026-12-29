"""486. Predict the Winner"""

PROBLEM = dict(
    num=486,
    slug='predict-the-winner',
    title='Predict the Winner',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Two players take turns taking a number from either end of `nums` and adding it to their score; both play as well as possible. Return whether player 1 wins or ties.

**Example**
```
[1,5,2]     → false
[1,5,233,7] → true
```

**Constraints**
* `1 <= nums.length <= 20`
""",
    test=r"""
static PredictTheWinner solution;

TEST(examples) {
    expectFalse(solution.predictTheWinner({1, 5, 2}));
    expectTrue(solution.predictTheWinner({1, 5, 233, 7}));
    expectTrue(solution.predictTheWinner({0}));
    expectTrue(solution.predictTheWinner({2, 2}));
}
""",
    versions=[
        dict(
            name='Play out all games',
            idea='Recursively try both ends for every turn.',
            approach=r"""
**Minimax.** The same lead, computed without storing results; intervals are solved many times.

* Time: **O(2^n)** — two choices per turn.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class PredictTheWinner {
public:
    bool predictTheWinner(const std::vector<int>& nums) {
        return lead(nums, 0, static_cast<int>(nums.size()) - 1) >= 0;
    }

private:
    int lead(const std::vector<int>& nums, int i, int j) {
        if (i == j) return nums[i];
        return std::max(nums[i] - lead(nums, i + 1, j), nums[j] - lead(nums, i, j - 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  let c = 0; A.step('Try both ends at every turn.', A.arr('nums', a)); const f = (i, j) => { c++; if (i === j) return a[i]; const l = a[i] - f(i + 1, j), r = a[j] - f(i, j - 1); A.step(`On ${i} to ${j}: taking ${a[i]} leads by ${l}, taking ${a[j]} by ${r}.`, A.arr('nums', a, { range: [i, j], hl: { [l >= r ? i : j]: 'ok' } }), A.vars({ calls: c })); return Math.max(l, r); }; const r = f(0, a.length - 1); A.step(`Lead ${r} after ${c} calls: ${r >= 0 ? 'player 1 does not lose' : 'player 1 loses'}.`, A.text('Result', r >= 0, r >= 0 ? 'ok' : 'bad'));
}
A.scenario('Player 1 wins', '[1,5,233,7]', () => run([1, 5, 233, 7]));
""",
        ),
        dict(
            name='Best score difference',
            idea='Store by how much the player to move can beat the other one on each interval.',
            approach=r"""
**One number instead of two scores.** `lead[i][j]` is the best lead of the player to move on `nums[i..j]`. After taking `nums[i]`, the opponent has the lead `lead[i + 1][j]`, so the result is `nums[i] - lead[i + 1][j]`; the same goes for the right end. A single row is enough when `i` goes downwards.

* Time: **O(n²)** — every interval once.
* Space: **O(n)** — one row.
""",
            code=r"""
class PredictTheWinner {
public:
    bool predictTheWinner(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> lead(n);
        for (int i = n - 1; i >= 0; --i) {
            lead[i] = nums[i];
            for (int j = i + 1; j < n; ++j) lead[j] = std::max(nums[i] - lead[j], nums[j] - lead[j - 1]);
        }
        return lead[n - 1] >= 0;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, d = a.map(() => a.map(() => '')); A.step('How far ahead can the player to move get on each interval?', A.arr('nums', a), A.grid('lead for i..j', d)); for (let i = n - 1; i >= 0; i--) for (let j = i; j < n; j++) { if (i === j) { d[i][j] = a[i]; A.step(`Only ${a[i]} is left: take it.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('lead for i..j', d, { hl: { [`${i},${j}`]: 'cur' } })); continue; } const l = a[i] - d[i + 1][j], r = a[j] - d[i][j - 1]; d[i][j] = Math.max(l, r); A.step(`${i} to ${j}: left gives ${a[i]} − (${d[i + 1][j]}) = ${l}, right ${a[j]} − (${d[i][j - 1]}) = ${r}. Best ${d[i][j]}.`, A.arr('nums', a, { range: [i, j], hl: { [l >= r ? i : j]: 'ok' } }), A.grid('lead for i..j', d, { hl: { [`${i},${j}`]: 'ok', [`${i + 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' } })); } const w = d[0][n - 1] >= 0; A.step(`Player 1 ends with a lead of ${d[0][n - 1]}: ${w ? 'wins or ties' : 'loses'}.`, A.text('Result', w, w ? 'ok' : 'bad'));
}
A.scenario('Player 1 loses', '[1,5,2]', () => run([1, 5, 2]));
A.scenario('Player 1 wins', '[1,5,233,7]', () => run([1, 5, 233, 7]));
""",
        ),
    ],
)
