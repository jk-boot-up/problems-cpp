"""134. Gas Station"""

PROBLEM = dict(
    num=134,
    slug='gas-station',
    title='Gas Station',
    diff='Medium',
    topic='Array / String',
    spec=r"""
There are `n` gas stations on a circular route. Station `i` gives `gas[i]` fuel, and driving from station `i` to `i + 1`
costs `cost[i]`. Starting with an empty tank, return the index of the station from which you can drive all the way around
once, or `-1` if impossible. If a solution exists it is unique.

**Example 1**
```
Input:  gas = [1,2,3,4,5], cost = [3,4,5,1,2]
Output: 3
```

**Example 2**
```
Input:  gas = [2,3,4], cost = [3,4,3]
Output: -1
```

**Constraints**
* `1 <= n <= 10^5`
* `0 <= gas[i], cost[i] <= 10^4`
""",
    test=r"""
static GasStation solution;

TEST(example1) { expectEqual(3, solution.canCompleteCircuit({1, 2, 3, 4, 5}, {3, 4, 5, 1, 2})); }

TEST(impossible) { expectEqual(-1, solution.canCompleteCircuit({2, 3, 4}, {3, 4, 3})); }

TEST(singleStation) { expectEqual(0, solution.canCompleteCircuit({5}, {4})); }
""",
    versions=[
        dict(
            name='Simulate every start',
            idea='Try each station as the start and drive around until the tank runs dry.',
            approach=r"""
**Brute force.** For every start `s`, drive `n` legs, adding `gas` and subtracting `cost`. If the tank never drops below zero,
`s` works.

* Time: **O(n²)** — n starts × up to n legs.
* Space: **O(1)** — a tank counter.
""",
            code=r"""
class GasStation {
public:
    int canCompleteCircuit(const std::vector<int>& gas, const std::vector<int>& cost) {
        int n = std::ssize(gas);
        for (int start = 0; start < n; ++start) {
            int tank = 0, legs = 0;
            while (legs < n) {
                int i = (start + legs) % n;
                tank += gas[i] - cost[i];
                if (tank < 0) break;
                ++legs;
            }
            if (legs == n) return start;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(gas, cost) {
  const n = gas.length, d = gas.map((g, i) => g - cost[i]);
  A.step('Net fuel per station is gas minus cost. Try each station as the start.', A.arr('gas − cost', d));
  for (let s = 0; s < n; s++) {
    let tank = 0, legs = 0;
    const hl = [];
    while (legs < n) { const i = (s + legs) % n; tank += d[i]; if (tank < 0) { hl.push([i, 'bad']); break; } hl.push([i, 'ok']); legs++; }
    A.step(legs === n ? `Starting at ${s}, the tank never runs dry. Answer: ${s}.` : `Starting at ${s}, the tank runs dry after ${legs + 1} leg${legs ? 's' : ''}.`, A.arr('gas − cost', d, { ptr: [[s, 'start']], hl }), A.vars({ start: s, tank }));
    if (legs === n) { A.step(`Station ${s} works, but we may have re-driven many legs to find it: O(n²) in the worst case.`, A.text('Result', s, 'ok')); return; }
  }
  A.step('No start works.', A.text('Result', -1, 'bad'));
}
A.scenario('Start in the middle', 'gas = [1,2,3,4,5], cost = [3,4,5,1,2]', () => run([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]));
""",
        ),
        dict(
            name='Greedy single pass',
            idea='If total gas ≥ total cost a solution exists; whenever the tank goes negative, the start must be after this station.',
            approach=r"""
**Greedy single pass.** Track `total = Σ(gas - cost)`; if it is negative, no start works. Also track the current `tank`
from a candidate `start`. If `tank` drops below 0 at station `i`, no station between `start` and `i` can be the start
(each would arrive at `i` with even less fuel), so set `start = i + 1` and reset the tank.

* Time: **O(n)** — one pass around the stations.
* Space: **O(1)** — three running numbers.
""",
            code=r"""
class GasStation {
public:
    int canCompleteCircuit(const std::vector<int>& gas, const std::vector<int>& cost) {
        int total = 0, tank = 0, start = 0;
        for (int i = 0; i < std::ssize(gas); ++i) {
            int diff = gas[i] - cost[i];
            total += diff;
            tank += diff;
            if (tank < 0) {
                start = i + 1;
                tank = 0;
            }
        }
        return total >= 0 ? start : -1;
    }
};
""",
            trace=r"""
function run(gas, cost) {
  const n = gas.length, diff = gas.map((g, i) => g - cost[i]);
  let total = 0, tank = 0, start = 0;
  A.step('For each station, gas minus cost is the net fuel gained by leaving it. We look for a start where the tank never goes negative.', A.arr('gas', gas), A.arr('cost', cost), A.arr('gas − cost', diff), A.vars({ start, tank, total }));
  for (let i = 0; i < n; i++) {
    total += diff[i]; tank += diff[i];
    const hl = diff.map((_, t) => [t, t < start ? 'dim' : t === i ? (tank < 0 ? 'bad' : 'cur') : t > start - 1 && t < i ? 'sel' : '']);
    if (tank < 0) {
      A.step(`At station ${i} the tank drops to ${tank}. No station from ${start} to ${i} can be the start, so try station ${i + 1} next with an empty tank.`, A.arr('gas − cost', diff, { ptr: [[start, 'start'], [i, 'i']], hl }), A.vars({ start: i + 1, tank: 0, total }));
      start = i + 1; tank = 0;
    } else A.step(`Station ${i} adds ${diff[i]}, so the tank holds ${tank}. Keep going.`, A.arr('gas − cost', diff, { ptr: [[start, 'start'], [i, 'i']], hl }), A.vars({ start, tank, total }));
  }
  if (total >= 0) A.step(`Total net fuel is ${total}, which is not negative, so a full loop is possible. It starts at station ${start}.`, A.arr('gas − cost', diff, { hl: { [start]: 'ok' }, ptr: [[start, 'start']] }), A.text('Result', start, 'ok'));
  else A.step(`Total net fuel is ${total}. The route needs more fuel than all the stations provide, so the answer is -1.`, A.arr('gas − cost', diff), A.text('Result', -1, 'bad'));
}
A.scenario('Start in the middle', 'gas = [1,2,3,4,5], cost = [3,4,5,1,2]', () => run([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]));
A.scenario('Edge: impossible', 'gas = [2,3,4], cost = [3,4,3]', () => run([2, 3, 4], [3, 4, 3]));
""",
        ),
    ],
)
