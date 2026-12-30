"""2251. Number of Flowers in Full Bloom"""

PROBLEM = dict(
    num=2251,
    slug='number-of-flowers-in-full-bloom',
    title='Number of Flowers in Full Bloom',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
Flower `i` blooms from `start` to `end`, both inclusive. Person `j` arrives at time `people[j]`. Return for every person how many flowers are in bloom.

**Example**
```
[[1,6],[3,7],[9,12],[4,13]], people = [2,3,7,11] → [1,2,2,2]
[[1,10],[3,3]], people = [3,3,2]                 → [2,2,1]
```

**Constraints**
* up to `5 * 10^4` flowers and people, times up to `10^9`
""",
    test=r"""
static FlowersInFullBloom solution;

TEST(examples) {
    expectEqual({1, 2, 2, 2}, solution.fullBloomFlowers({{1, 6}, {3, 7}, {9, 12}, {4, 13}}, {2, 3, 7, 11}));
    expectEqual({2, 2, 1}, solution.fullBloomFlowers({{1, 10}, {3, 3}}, {3, 3, 2}));
    expectEqual({0, 1, 1, 0}, solution.fullBloomFlowers({{5, 6}}, {4, 5, 6, 7}));
}
""",
    versions=[
        dict(
            name='Check every flower for every person',
            idea='Count the intervals that contain the arrival time.',
            approach=r"""
**Brute force.** Test `start <= t <= end` for all pairs.

* Time: **O(n · p)** — all pairs.
* Space: **O(1)** — besides the answer.
""",
            code=r"""
class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        std::vector<int> answer(people.size());
        for (int j = 0; j < std::ssize(people); ++j)
            for (const std::vector<int>& f : flowers)
                if (f[0] <= people[j] && people[j] <= f[1]) ++answer[j];
        return answer;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(F, P) {
  const L = F.map(f => f.join('–')), r = []; A.step('Test every flower for each person.', A.arr('flowers', L)); P.forEach(t => { const o = F.map(f => f[0] <= t && t <= f[1]), n = o.filter(Boolean).length; r.push(n); A.step(`Time ${t}: ${n} in bloom.`, A.arr('flowers', L, { hl: Object.fromEntries(o.map((x, i) => [i, x ? 'ok' : 'bad'])) }), A.arr('answer', r)); }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
""",
        ),
        dict(
            name='Difference map',
            idea='Add 1 at every start and subtract 1 after every end; the running sum is the number of open flowers.',
            approach=r"""
**Sweep line.** A `std::map` stores the changes. Turning them into running sums gives, for each point of change, the number of flowers from then on. The entry in front of `upper_bound` is the last change before a person arrives.

* Time: **O((n + p) log n)** — map operations.
* Space: **O(n)** — up to 2n points of change.
""",
            code=r"""
class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        std::map<int, int> open = {{0, 0}};  // time -> change, then the number of open flowers from that time on
        for (const std::vector<int>& f : flowers) {
            ++open[f[0]];
            --open[f[1] + 1];
        }
        int sum = 0;
        for (auto& [time, value] : open) value = sum += value;
        std::vector<int> answer;
        for (int arrival : people) answer.push_back(std::prev(open.upper_bound(arrival))->second);
        return answer;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(F, P) {
  const d = {}; A.step('Record +1 at each start and −1 one day after each end.', A.arr('flowers', F.map(f => f.join('–')))); F.forEach(([a, b], i) => { d[a] = (d[a] || 0) + 1; d[b + 1] = (d[b + 1] || 0) - 1; A.step(`Flower ${a}–${b}: +1 at ${a}, −1 at ${b + 1}.`, A.arr('flowers', F.map(f => f.join('–')), { hl: { [i]: 'cur' } }), A.map('changes', d)); }); const K = Object.keys(d).map(Number).sort((x, y) => x - y); let s = 0; const o = {}; K.forEach(k => (o[k] = s += d[k])); A.step('Running sums give the number of open flowers from each day on.', A.arr('from day', K), A.arr('open', K.map(k => o[k]))); const r = P.map(t => { const i = K.filter(k => k <= t).length - 1, x = i < 0 ? 0 : o[K[i]]; A.step(`Time ${t}: ${i < 0 ? 'before the first flower' : `last change at ${K[i]}`}: ${x} open.`, A.arr('from day', K, { hl: { [i]: 'cur' } }), A.arr('open', K.map(k => o[k]), { hl: { [i]: 'ok' } })); return x; }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
""",
        ),
        dict(
            name='Started minus ended',
            idea='At time t, the open flowers are those that have started, without those that have already ended.',
            approach=r"""
**Two independent counts.** Which start belongs to which end does not matter. Sort all starts and all ends. The number of starts `<= t` minus the number of ends `< t` is the answer; both come from binary search.

* Time: **O((n + p) log n)** — sorting, then two searches per person.
* Space: **O(n)** — two sorted arrays.
""",
            code=r"""
class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        int n = std::ssize(flowers);
        std::vector<int> starts(n);
        std::vector<int> ends(n);
        for (int i = 0; i < n; ++i) {
            starts[i] = flowers[i][0];
            ends[i] = flowers[i][1];
        }
        std::sort(starts.begin(), starts.end());
        std::sort(ends.begin(), ends.end());
        std::vector<int> answer(people.size());
        for (int j = 0; j < std::ssize(people); ++j) answer[j] = below(starts, people[j] + 1) - below(ends, people[j]);
        return answer;
    }

private:
    /** How many values are smaller than x. */
    int below(const std::vector<int>& sorted, int x) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(F, P) {
  const s = F.map(f => f[0]).sort((a, b) => a - b), e = F.map(f => f[1]).sort((a, b) => a - b), r = []; A.step('Sort starts and ends separately.', A.arr('flowers', F.map(f => f.join('–'))), A.arr('starts', s), A.arr('ends', e)); P.forEach(t => { const a = s.filter(x => x <= t).length, b = e.filter(x => x < t).length; r.push(a - b); A.step(`Time ${t}: ${a} have started, ${b} have ended before: ${a - b} in bloom.`, A.arr('starts', s, { hl: Object.fromEntries([...Array(a).keys()].map(i => [i, 'ok'])) }), A.arr('ends', e, { hl: Object.fromEntries([...Array(b).keys()].map(i => [i, 'bad'])) }), A.arr('answer', r)); }); A.step(`Answers: [${r}].`, A.arr('Result', r));
}
A.scenario('Four flowers', 'people at 2, 3, 7, 11', () => run([[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]));
A.scenario('Bloom for one day', 'people at 3, 3, 2', () => run([[1, 10], [3, 3]], [3, 3, 2]));
""",
        ),
    ],
)
