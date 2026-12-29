"""1854. Maximum Population Year"""

PROBLEM = dict(
    num=1854,
    slug='maximum-population-year',
    title='Maximum Population Year',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
`logs[i] = [birth, death]`; a person counts from the year of birth up to the year before death. Return the earliest year with the largest population.

**Example**
```
[[1993,1999],[2000,2010]]             → 1993
[[1950,1961],[1960,1971],[1970,1981]] → 1960
```

**Constraints**
* `1 <= logs.length <= 100`, years 1950 to 2050
""",
    test=r"""
static MaximumPopulationYear solution;

TEST(examples) {
    expectEqual(1993, solution.maximumPopulation({{1993, 1999}, {2000, 2010}}));
    expectEqual(1960, solution.maximumPopulation({{1950, 1961}, {1960, 1971}, {1970, 1981}}));
    expectEqual(1950, solution.maximumPopulation({{1950, 2050}}));
}
""",
    versions=[
        dict(
            name='Count for each birth year',
            idea='The population is largest in some year of birth; count the living people there.',
            approach=r"""
**Candidates.** The population only rises when somebody is born, so the earliest maximum is a birth year. Count for each of them; for ties, take the earlier one.

* Time: **O(n²)** — `n` candidates, `n` people each.
* Space: **O(1)**
""",
            code=r"""
class MaximumPopulationYear {
public:
    int maximumPopulation(const std::vector<std::vector<int>>& logs) {
        int best = 0, year = 0;
        for (const std::vector<int>& candidate : logs) {
            int alive = 0, y = candidate[0];
            for (const std::vector<int>& p : logs)
                if (p[0] <= y && y < p[1]) ++alive;
            if (alive > best || (alive == best && y < year)) {
                best = alive;
                year = y;
            }
        }
        return year;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(L) {
  let m = 0, y = 0; const T = L.map(p => p.join('–')); A.step('Check every year of birth.', A.arr('logs', T, { noIdx: true })); L.forEach(([b], i) => { const o = L.map(p => p[0] <= b && b < p[1]), n = o.filter(Boolean).length; if (n > m || (n === m && b < y)) { m = n; y = b; } A.step(`${b}: ${n} alive.`, A.arr('logs', T, { noIdx: true, hl: Object.fromEntries(o.map((x, j) => [j, x ? 'ok' : ''])) }), A.vars({ best: m, year: y })); }); A.step(`Year ${y}.`, A.text('Result', y, 'ok'));
}
A.scenario('Four people', '4 people', () => run([[1980, 2000], [1990, 1995], [1994, 2010], [1995, 2005]]));
""",
        ),
        dict(
            name='Births and deaths per year',
            idea='Record +1 for a birth and -1 for a death and add up over the years.',
            approach=r"""
**Difference array.** The population changes only in years with a birth or a death. The prefix sum over 101 years gives the population of each; a strict comparison keeps the earliest maximum.

* Time: **O(n)** — plus 101 years.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class MaximumPopulationYear {
public:
    int maximumPopulation(const std::vector<std::vector<int>>& logs) {
        std::vector<int> change(101);
        for (const std::vector<int>& p : logs) {
            ++change[p[0] - 1950];
            --change[p[1] - 1950];
        }
        int best = 0, year = 0, alive = 0;
        for (int i = 0; i < 101; ++i) {
            alive += change[i];
            if (alive > best) {
                best = alive;
                year = 1950 + i;
            }
        }
        return year;
    }
};
""",
            trace=r"""
function run(L) {
  const Y = [...new Set(L.flat())].sort((a, b) => a - b), c = Y.map(() => 0); A.step('Record the changes per year. Only years with a change are shown.', A.arr('logs', L.map(p => p.join('–')), { noIdx: true }), A.arr('year', Y, { noIdx: true }), A.arr('change', c, { noIdx: true })); for (const [b, d] of L) { c[Y.indexOf(b)]++; c[Y.indexOf(d)]--; A.step(`${b} to ${d}: +1 and −1.`, A.arr('year', Y, { noIdx: true, hl: { [Y.indexOf(b)]: 'ok', [Y.indexOf(d)]: 'bad' } }), A.arr('change', c, { noIdx: true })); } let a = 0, m = 0, y = 0; Y.forEach((q, i) => { a += c[i]; if (a > m) { m = a; y = q; } A.step(`${q}: ${a} alive.`, A.arr('year', Y, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('change', c, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ alive: a, best: m, year: y })); }); A.step(`Year ${y}.`, A.text('Result', y, 'ok'));
}
A.scenario('Overlapping lives', '3 people', () => run([[1950, 1961], [1960, 1971], [1970, 1981]]));
A.scenario('Four people', '4 people', () => run([[1980, 2000], [1990, 1995], [1994, 2010], [1995, 2005]]));
""",
        ),
    ],
)
