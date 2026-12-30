"""1482. Minimum Number of Days to Make m Bouquets"""

PROBLEM = dict(
    num=1482,
    slug='minimum-number-of-days-to-make-m-bouquets',
    title='Minimum Number of Days to Make m Bouquets',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Flower `i` blooms on day `bloomDay[i]`. A bouquet needs `k` neighbouring flowers. Return the first day on which `m` bouquets can be made, or -1 if that is impossible.

**Example**
```
[1,10,3,10,2], m = 3, k = 1      → 3
[1,10,3,10,2], m = 3, k = 2      → -1
[7,7,7,7,12,7,7], m = 2, k = 3   → 12
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= bloomDay[i] <= 10^9`
""",
    test=r"""
static DaysForBouquets solution;

TEST(examples) {
    expectEqual(3, solution.minDays({1, 10, 3, 10, 2}, 3, 1));
    expectEqual(-1, solution.minDays({1, 10, 3, 10, 2}, 3, 2));
    expectEqual(12, solution.minDays({7, 7, 7, 7, 12, 7, 7}, 2, 3));
    expectEqual(1000000000, solution.minDays({1000000000, 1000000000}, 1, 1));
}
""",
    versions=[
        dict(
            name='Try the bloom days in order',
            idea='Only bloom days matter: sort them and test one after another.',
            approach=r"""
**Linear search.** The number of bouquets changes only on a day when something blooms. Test these days from the earliest on.

* Time: **O(n²)** — up to n days, each checked in O(n).
* Space: **O(n)** — the sorted days.
""",
            code=r"""
class DaysForBouquets {
public:
    int minDays(const std::vector<int>& bloomDay, int m, int k) {
        std::vector<int> days = bloomDay;
        std::sort(days.begin(), days.end());
        for (int day : days) {
            int made = 0, row = 0;
            for (int d : bloomDay) {
                row = d <= day ? row + 1 : 0;
                if (row == k) {
                    ++made;
                    row = 0;
                }
            }
            if (made >= m) return day;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(b, m, k) {
  const D = [...new Set(b)].sort((x, y) => x - y); A.step(`Days on which something blooms: ${D.join(', ')}.`, A.arr('bloomDay', b));
  for (const d of D) { let n = 0, r = 0; b.forEach(x => { r = x <= d ? r + 1 : 0; if (r === k) { n++; r = 0; } }); A.step(`Day ${d}: ${n} bouquet${n === 1 ? '' : 's'}.`, A.arr('bloomDay', b, { hl: Object.fromEntries(b.map((x, i) => [i, x <= d ? 'ok' : 'bad'])) })); if (n >= m) { A.step(`Day ${d} is the first that is enough.`, A.text('Result', d, 'ok')); return; } }
}
A.scenario('Single flowers', 'm = 3, k = 1', () => run([1, 10, 3, 10, 2], 3, 1));
""",
        ),
        dict(
            name='Binary search on the day',
            idea='If some day is enough, every later day is too, so search for the first one.',
            approach=r"""
**Check one day.** Count neighbouring open flowers; at `k` in a row make a bouquet and start again at 0; a closed flower also resets the count. Search the days between the smallest and largest bloom day. If `m · k > n` there are not enough flowers at all.

* Time: **O(n log D)** — `D` is the largest bloom day.
* Space: **O(1)**
""",
            code=r"""
class DaysForBouquets {
public:
    int minDays(const std::vector<int>& bloomDay, int m, int k) {
        if (static_cast<long long>(m) * k > std::ssize(bloomDay)) return -1;
        int lo = INT_MAX, hi = 0;
        for (int d : bloomDay) {
            lo = std::min(lo, d);
            hi = std::max(hi, d);
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    int bouquets(const std::vector<int>& bloomDay, int day, int k) {
        int made = 0, row = 0;
        for (int d : bloomDay) {
            row = d <= day ? row + 1 : 0;
            if (row == k) {
                ++made;
                row = 0;
            }
        }
        return made;
    }
};
""",
            trace=r"""
function run(b, m, k) {
  let lo = Math.min(...b), hi = Math.max(...b); A.step(`${m} bouquets of ${k} need ${m * k} flowers; there are ${b.length}.`, A.arr('bloomDay', b)); if (m * k > b.length) { A.step('Not enough flowers, no matter how long we wait.', A.arr('bloomDay', b, { hl: Object.fromEntries(b.map((_, i) => [i, 'bad'])) })); A.step('This is checked first, before any search.', A.vars({ needed: m * k, flowers: b.length })); A.step('Impossible.', A.text('Result', -1, 'bad')); return; }
  while (lo < hi) { const d = (lo + hi) >> 1; let n = 0, r = []; const hl = {}; b.forEach((x, i) => { hl[i] = x <= d ? 'sel' : 'bad'; if (x <= d) r.push(i); else r = []; if (r.length === k) { r.forEach(j => (hl[j] = 'ok')); n++; r = []; } }); A.step(`Day ${d}: ${n} bouquet${n === 1 ? '' : 's'}. ${n >= m ? 'Enough: try earlier.' : 'Too few: wait longer.'}`, A.arr('bloomDay', b, { hl }), A.vars({ from: lo, to: hi, day: d })); if (n >= m) hi = d; else lo = d + 1; }
  A.step(`First possible day: ${lo}.`, A.text('Result', lo, 'ok'));
}
A.scenario('Neighbours needed', 'm = 2, k = 3', () => run([7, 7, 7, 7, 12, 7, 7], 2, 3));
A.scenario('Single flowers', 'm = 3, k = 1', () => run([1, 10, 3, 10, 2], 3, 1));
A.scenario('Not enough flowers', 'm = 3, k = 2', () => run([1, 10, 3, 10, 2], 3, 2));
""",
        ),
    ],
)
