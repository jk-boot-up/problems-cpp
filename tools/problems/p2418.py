"""2418. Sort the People"""

PROBLEM = dict(
    num=2418,
    slug='sort-the-people',
    title='Sort the People',
    diff='Easy',
    topic='Sorting',
    spec=r"""
`names[i]` has the height `heights[i]`; all heights differ. Return the names from tallest to shortest.

**Example**
```
["Mary","John","Emma"], [180,165,170] → ["Mary","Emma","John"]
["Alice","Bob","Bob"], [155,185,150]  → ["Bob","Alice","Bob"]
```

**Constraints**
* up to `1000` people
""",
    test=r"""
static SortPeople solution;

TEST(examples) {
    expectEqual({"Mary", "Emma", "John"}, solution.sortPeople({"Mary", "John", "Emma"}, {180, 165, 170}));
    expectEqual({"Bob", "Alice", "Bob"}, solution.sortPeople({"Alice", "Bob", "Bob"}, {155, 185, 150}));
}
""",
    versions=[
        dict(
            name='Count the taller people',
            idea='The place of each person is the number of taller people.',
            approach=r"""
**Rank by counting.** All heights differ, so every person gets a different place. No sorting is needed.

* Time: **O(n²)** — compare everybody with everybody.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SortPeople {
public:
    std::vector<std::string> sortPeople(const std::vector<std::string>& names, const std::vector<int>& heights) {
        std::vector<std::string> out(names.size());
        for (int i = 0; i < std::ssize(names); ++i) {
            int taller = 0;
            for (int h : heights)
                if (h > heights[i]) ++taller;
            out[taller] = names[i];
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(N, H) {
  const R = N.map(() => ''); A.step('Count the taller ones for each person.', A.arr('names', N), A.arr('heights', H)); N.forEach((n, i) => { const T = H.flatMap((h, j) => (h > H[i] ? [j] : [])); R[T.length] = n; A.step(`${n}: ${T.length} taller, so place ${T.length}.`, A.arr('heights', H, { hl: { [i]: 'cur', ...Object.fromEntries(T.map(j => [j, 'alt'])) } }), A.arr('out', R, { hl: { [T.length]: 'ok' } })); }); A.step('Sorted.', A.arr('Result', R));
}
A.scenario('Four people', 'different names', () => run(['Mary', 'John', 'Emma', 'Liam'], [180, 165, 170, 177]));
""",
        ),
        dict(
            name='Sort the indices',
            idea='Sort indices by height, then read the names in this order.',
            approach=r"""
**Keep both arrays together.** Sorting indices avoids pairs and leaves the input unchanged. A map from name to height would fail, since names can repeat.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.
""",
            code=r"""
class SortPeople {
public:
    std::vector<std::string> sortPeople(const std::vector<std::string>& names, const std::vector<int>& heights) {
        std::vector<int> order(names.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return -heights[a] < -heights[b]; });
        std::vector<std::string> out(names.size());
        for (int i = 0; i < std::ssize(out); ++i) out[i] = names[order[i]];
        return out;
    }
};
""",
            trace=r"""
function run(N, H) {
  const O = N.map((_, i) => i), R = N.map(() => ''); A.step('Names and heights belong together by index.', A.arr('names', N), A.arr('heights', H)); O.sort((a, b) => H[b] - H[a]); A.step('Sort the indices by falling height.', A.arr('heights', H), A.arr('order', O)); O.forEach((i, k) => { R[k] = N[i]; A.step(`Place ${k}: index ${i}, ${N[i]} with ${H[i]}.`, A.arr('names', N, { hl: { [i]: 'cur' } }), A.arr('order', O, { hl: { [k]: 'cur' } }), A.arr('out', R, { hl: { [k]: 'ok' } })); }); A.step('Sorted.', A.arr('Result', R));
}
A.scenario('Four people', 'different names', () => run(['Mary', 'John', 'Emma', 'Liam'], [180, 165, 170, 177]));
A.scenario('Equal names', 'Bob twice', () => run(['Alice', 'Bob', 'Bob'], [155, 185, 150]));
""",
        ),
    ],
)
