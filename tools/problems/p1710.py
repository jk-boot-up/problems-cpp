"""1710. Maximum Units on a Truck"""

PROBLEM = dict(
    num=1710,
    slug='maximum-units-on-a-truck',
    title='Maximum Units on a Truck',
    diff='Easy',
    topic='Greedy',
    spec=r"""
`boxTypes[i] = [count, unitsPerBox]`. A truck holds at most `truckSize` boxes. Return the maximum total units it can carry.

**Example**
```
boxTypes = [[1,3],[2,2],[3,1]], truckSize = 4 → 8
boxTypes = [[5,10],[2,5],[4,7],[3,9]], truckSize = 10 → 91
```

**Constraints**
* `1 <= boxTypes.length <= 1000`, `1 <= count, unitsPerBox <= 1000`, `1 <= truckSize <= 10^6`
""",
    test=r"""
static MaximumUnitsOnTruck solution;

TEST(examples) {
    expectEqual(8, solution.maximumUnits({{1, 3}, {2, 2}, {3, 1}}, 4));
    expectEqual(91, solution.maximumUnits({{5, 10}, {2, 5}, {4, 7}, {3, 9}}, 10));
    expectEqual(10, solution.maximumUnits({{1, 3}, {2, 2}, {3, 1}}, 100));
}
""",
    versions=[
        dict(
            name='Sort the box types',
            idea='Load the types with the most units first.',
            approach=r"""
**Greedy.** Every box needs the same room, so the units per box decide. Only the last type may be loaded in part.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class MaximumUnitsOnTruck {
public:
    int maximumUnits(std::vector<std::vector<int>> boxTypes, int truckSize) {
        std::stable_sort(boxTypes.begin(), boxTypes.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return b[1] < a[1]; });
        int units = 0;
        for (const std::vector<int>& type : boxTypes) {
            int boxes = std::min(type[0], truckSize);
            units += boxes * type[1];
            truckSize -= boxes;
        }
        return units;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(B, t) {
  A.step(`Room for ${t} boxes.`, A.grid('boxes, units', B)); B = B.slice().sort((a, b) => b[1] - a[1]); let u = 0; A.step('Sort by units per box.', A.grid('boxes, units', B), A.vars({ room: t, units: u })); B.forEach(([n, k], i) => { const m = Math.min(n, t); u += m * k; t -= m; A.step(m ? `Load ${m} box${m > 1 ? 'es' : ''} with ${k} units each.` : 'The truck is full.', A.grid('boxes, units', B, { hl: { [`${i},0`]: m === n ? 'ok' : m ? 'alt' : 'bad', [`${i},1`]: m === n ? 'ok' : m ? 'alt' : 'bad' } }), A.vars({ room: t, units: u })); }); A.step(`${u}.`, A.text('Result', u, 'ok'));
}
A.scenario('Truck gets full', 'truckSize 10', () => run([[5, 10], [2, 5], [4, 7], [3, 9]], 10));
A.scenario('Room is left', 'truckSize 8', () => run([[1, 3], [2, 2], [3, 1]], 8));
""",
        ),
        dict(
            name='Greedy by units per box',
            idea='Load the boxes with the most units per box first.',
            approach=r"""
**Best boxes first.** Every box takes one slot, so a box with more units is always at least as good. Unit counts are at most 1000, so
bucket the box counts by units (no comparison sort needed) and load from 1000 down until the truck is full.

* Time: **O(n + U)** — `U = 1000`.
* Space: **O(U)** — one counter for each possible number of units.
""",
            code=r"""
class MaximumUnitsOnTruck {
public:
    int maximumUnits(const std::vector<std::vector<int>>& boxTypes, int truckSize) {
        std::vector<int> boxesWithUnits(1001);
        for (const std::vector<int>& b : boxTypes) boxesWithUnits[b[1]] += b[0];
        int units = 0;
        for (int u = 1000; u >= 1 && truckSize > 0; --u) {
            int take = std::min(truckSize, boxesWithUnits[u]);
            units += take * u;
            truckSize -= take;
        }
        return units;
    }
};
""",
            trace=r"""
function run(boxes, size) {
  const sorted = boxes.slice().sort((a, b) => b[1] - a[1]); let left = size, units = 0;
  A.step(`Each box uses one of ${size} slots, so load the richest boxes first.`, A.arr('boxes [count, units]', sorted.map(b => `[${b}]`)), A.vars({ slots: left, units }));
  for (let i = 0; i < sorted.length && left > 0; i++) {
    const [c, u] = sorted[i], take = Math.min(c, left); left -= take; units += take * u;
    A.step(`Load ${take} of ${c} box${c > 1 ? 'es' : ''} with ${u} unit${u > 1 ? 's' : ''} each: +${take * u}.`, A.arr('boxes [count, units]', sorted.map(b => `[${b}]`), { hl: { [i]: take === c ? 'ok' : 'cur' } }), A.vars({ slots: left, units }));
  }
  A.step(`The truck carries ${units} units.`, A.text('Result', units, 'ok'));
}
A.scenario('Example', 'truckSize 10', () => run([[5, 10], [2, 5], [4, 7], [3, 9]], 10));
""",
        ),
    ],
)
