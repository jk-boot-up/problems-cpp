"""539. Minimum Time Difference"""

PROBLEM = dict(
    num=539,
    slug='minimum-time-difference',
    title='Minimum Time Difference',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Return the smallest difference in minutes between any two of the times `"HH:MM"`. The clock wraps around at midnight.

**Example**
```
["23:59","00:00"]         → 1
["00:00","23:59","00:00"] → 0
```

**Constraints**
* `2 <= timePoints.length <= 2 * 10^4`
""",
    test=r"""
static MinimumTimeDifference solution;

TEST(examples) {
    expectEqual(1, solution.findMinDifference({"23:59", "00:00"}));
    expectEqual(0, solution.findMinDifference({"00:00", "23:59", "00:00"}));
    expectEqual(147, solution.findMinDifference({"05:31", "22:08", "00:35"}));
    expectEqual(720, solution.findMinDifference({"12:00", "00:00"}));
}
""",
    versions=[
        dict(
            name='Sort the times',
            idea='After sorting, only neighbours can be closest.',
            approach=r"""
**Independent of the range.** Convert to minutes, sort, compare neighbours, and finally the last with the first plus one day.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the minutes.
""",
            code=r"""
class MinimumTimeDifference {
public:
    int findMinDifference(const std::vector<std::string>& timePoints) {
        int n = std::ssize(timePoints);
        std::vector<int> minutes(n);
        for (int i = 0; i < n; ++i) {
            std::vector<std::string> t = split(timePoints[i], ':');
            minutes[i] = 60 * std::stoi(t[0]) + std::stoi(t[1]);
        }
        std::sort(minutes.begin(), minutes.end());
        int best = minutes[0] + 1440 - minutes[n - 1];
        for (int i = 1; i < n; ++i) best = std::min(best, minutes[i] - minutes[i - 1]);
        return best;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(T) {
  const M = T.map(t => +t.slice(0, 2) * 60 + +t.slice(3)); A.step('Convert the times into minutes.', A.arr('times', T, { noIdx: true }), A.arr('minutes', M, { noIdx: true })); M.sort((a, b) => a - b); let b = M[0] + 1440 - M.at(-1); A.step(`Sort. Across midnight, the difference is ${b}.`, A.arr('minutes', M, { noIdx: true, hl: { 0: 'alt', [M.length - 1]: 'alt' } }), A.vars({ best: b })); for (let i = 1; i < M.length; i++) { b = Math.min(b, M[i] - M[i - 1]); A.step(`${M[i]} − ${M[i - 1]} = ${M[i] - M[i - 1]}.`, A.arr('minutes', M, { noIdx: true, hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Across midnight', '4 times', () => run(['23:50', '08:15', '00:05', '13:40']));
""",
        ),
        dict(
            name='Mark the minutes of the day',
            idea='A day has only 1440 minutes, so marks replace sorting.',
            approach=r"""
**Buckets.** Mark every minute that occurs; a minute that is marked twice gives 0. Then walk through the day and compare neighbouring marks. The last and the first mark are neighbours across midnight.

* Time: **O(n)** — plus a walk over 1440 minutes.
* Space: **O(1)** — 1440 marks.
""",
            code=r"""
class MinimumTimeDifference {
public:
    int findMinDifference(const std::vector<std::string>& timePoints) {
        std::vector<bool> marked(1440);
        for (const std::string& t : timePoints) {
            int minute = 60 * std::stoi(t.substr(0, 2)) + std::stoi(t.substr(3));
            if (marked[minute]) return 0;
            marked[minute] = true;
        }
        int first = -1, last = -1, best = 1440;
        for (int minute = 0; minute < 1440; ++minute) {
            if (!marked[minute]) continue;
            if (first < 0) first = minute;
            else best = std::min(best, minute - last);
            last = minute;
        }
        return std::min(best, first + 1440 - last);
    }
};
""",
            trace=r"""
function run(T) {
  const M = T.map(t => +t.slice(0, 2) * 60 + +t.slice(3)), S = []; const F = m => `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; A.step('Translate each time into minutes since midnight.', A.arr('times', T, { noIdx: true })); for (let i = 0; i < T.length; i++) { if (S.includes(M[i])) { A.step(`Minute ${M[i]} is marked already.`, A.arr('times', T, { noIdx: true, hl: { [i]: 'ok' } })); A.step('Two equal times.', A.text('Result', 0, 'ok')); return; } S.push(M[i]); A.step(`Mark minute ${M[i]}.`, A.arr('times', T, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('marked minutes', S.slice().sort((a, b) => a - b), { noIdx: true })); } S.sort((a, b) => a - b); let b = 1440; for (let i = 1; i < S.length; i++) { b = Math.min(b, S[i] - S[i - 1]); A.step(`${F(S[i - 1])} to ${F(S[i])}: ${S[i] - S[i - 1]} minutes.`, A.arr('marked minutes', S, { noIdx: true, hl: { [i - 1]: 'cur', [i]: 'cur' } }), A.vars({ best: b })); } const w = S[0] + 1440 - S.at(-1); b = Math.min(b, w); A.step(`Across midnight, ${F(S.at(-1))} to ${F(S[0])}: ${w} minutes.`, A.arr('marked minutes', S, { noIdx: true, hl: { 0: 'alt', [S.length - 1]: 'alt' } }), A.vars({ best: b })); A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Across midnight', '4 times', () => run(['23:50', '08:15', '00:05', '13:40']));
A.scenario('Equal times', '3 times', () => run(['07:30', '23:59', '07:30']));
""",
        ),
    ],
)
