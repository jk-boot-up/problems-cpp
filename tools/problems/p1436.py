"""1436. Destination City"""

PROBLEM = dict(
    num=1436,
    slug='destination-city',
    title='Destination City',
    diff='Easy',
    topic='Hash Map',
    spec=r"""
Each entry `[a, b]` is a direct path from city `a` to city `b`; together they form one line without a loop. Return the city where the line ends.

**Example**
```
[["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]] → "Sao Paulo"
```

**Constraints**
* up to `100` paths
""",
    test=r"""
static DestinationCity solution;

TEST(examples) {
    expectEqual("Sao Paulo", solution.destCity({{"London", "New York"}, {"New York", "Lima"}, {"Lima", "Sao Paulo"}}));
    expectEqual("A", solution.destCity({{"B", "C"}, {"D", "B"}, {"C", "A"}}));
    expectEqual("Z", solution.destCity({{"A", "Z"}}));
}
""",
    versions=[
        dict(
            name='Follow the paths',
            idea='Go from city to city and search the next path each time.',
            approach=r"""
**No extra memory.** Begin with the first target. As long as a path begins there, move on to its target.

* Time: **O(n²)** — one search per step.
* Space: **O(1)**
""",
            code=r"""
class DestinationCity {
public:
    std::string destCity(const std::vector<std::vector<std::string>>& paths) {
        std::string city = paths[0][1];
        for (int i = 0; i < std::ssize(paths); ++i) {
            if (paths[i][0] != city) continue;
            city = paths[i][1];
            i = -1;  // search again from the beginning
        }
        return city;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P) {
  const L = P.map(p => p.join(' → ')); let c = P[0][1], n = 0; A.step(`Begin with the first target ${c}.`, A.arr('paths', L, { noIdx: true, hl: { 0: 'cur' } }), A.vars({ city: c })); for (let i = 0; i < P.length; i++) { n++; const o = P[i][0] === c; A.step(o ? `A path begins in ${c}: go on to ${P[i][1]}.` : `This path does not begin in ${c}.`, A.arr('paths', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'cur' } }), A.vars({ city: o ? P[i][1] : c, comparisons: n })); if (o) { c = P[i][1]; i = -1; } } A.step(`No path begins in ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Paths in mixed order', '3 paths', () => run([['B', 'C'], ['D', 'B'], ['C', 'A']]));
""",
        ),
        dict(
            name='Set of start cities',
            idea='The destination is the only city from which no path begins.',
            approach=r"""
**Two passes.** Put all starting cities into a set. The target city that is not in the set is the answer.

* Time: **O(n)** — two passes, for names of limited length.
* Space: **O(n)** — the set.
""",
            code=r"""
class DestinationCity {
public:
    std::string destCity(const std::vector<std::vector<std::string>>& paths) {
        MyHashSet<std::string> starts;
        for (const std::vector<std::string>& path : paths) starts.insert(path[0]);
        for (const std::vector<std::string>& path : paths)
            if (!starts.contains(path[1])) return path[1];
        return "";
    }
};
""",
            trace=r"""
function run(P) {
  const L = P.map(p => p.join(' → ')), S = new Set(); A.step('Collect all cities where a path begins.', A.arr('paths', L, { noIdx: true })); P.forEach(([a], i) => { S.add(a); A.step(`${a} is a start.`, A.arr('paths', L, { noIdx: true, hl: { [i]: 'cur' } }), A.hashTable('starts', S, { hl: a })); }); for (let i = 0; i < P.length; i++) { const b = P[i][1], o = !S.has(b); A.step(o ? `${b} is not a start: this is the end.` : `${b} is also a start.`, A.arr('paths', L, { noIdx: true, hl: { [i]: o ? 'ok' : 'bad' } }), A.hashTable('starts', S, { hl: b })); if (o) { A.step(`${b}.`, A.text('Result', b, 'ok')); return; } } }
A.scenario('Paths in order', '3 paths', () => run([['London', 'New York'], ['New York', 'Lima'], ['Lima', 'Sao Paulo']]));
A.scenario('Paths in mixed order', '3 paths', () => run([['B', 'C'], ['D', 'B'], ['C', 'A']]));
""",
        ),
    ],
)
