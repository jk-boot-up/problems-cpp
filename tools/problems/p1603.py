"""1603. Design Parking System"""

PROBLEM = dict(
    num=1603,
    slug='design-parking-system',
    title='Design Parking System',
    diff='Easy',
    topic='Design',
    spec=r"""
A parking lot has `big`, `medium` and `small` places. `addCar(type)` (1 big, 2 medium, 3 small) parks a car in a place of its own size and returns true, or returns false if none is free.

**Example**
```
ParkingSystem(1, 1, 0): addCar(1) → true, addCar(2) → true, addCar(3) → false, addCar(1) → false
```

**Constraints**
* `0 <= places <= 1000`, up to `1000` calls
""",
    test=r"""
TEST(examples) {
    ParkingSystem p(1, 1, 0);
    expectTrue(p.addCar(1));
    expectTrue(p.addCar(2));
    expectFalse(p.addCar(3));
    expectFalse(p.addCar(1));
}
""",
    versions=[
        dict(
            name='Keep the parked cars',
            idea='Store every parked car and count those of the same type each time.',
            approach=r"""
**Recompute the state.** A list holds the parked cars. For each new car, count the cars of its type and compare with the capacity.

* Time: **O(n)** — per call, `n` parked cars.
* Space: **O(n)** — the list.
""",
            code=r"""
class ParkingSystem {
    std::vector<int> capacity;
    std::vector<int> parked;

public:
    ParkingSystem(int big, int medium, int small) { capacity = {0, big, medium, small}; }

    bool addCar(int carType) {
        int same = 0;
        for (int car : parked)
            if (car == carType) ++same;
        if (same == capacity[carType]) return false;
        parked.push_back(carType);
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(f, C) {
  const P = []; A.step('Keep a list of parked cars (1 big, 2 medium, 3 small).', A.arr('capacity', f, { noIdx: true }), A.arr('parked', P)); C.forEach(c => { const s = P.filter(x => x === c).length, ok = s < f[c - 1]; const hl = Object.fromEntries(P.map((x, i) => [i, x === c ? 'cur' : ''])); if (ok) { P.push(c); hl[P.length - 1] = 'ok'; } A.step(`Type ${c}: ${s} of ${f[c - 1]} places taken. ${ok ? 'Park it.' : 'Full.'}`, A.arr('capacity', f, { noIdx: true, hl: { [c - 1]: 'cur' } }), A.arr('parked', P, { hl })); });
}
A.scenario('No small places', '(1, 1, 0)', () => run([1, 1, 0], [1, 2, 3, 1]));
""",
        ),
        dict(
            name='One counter per size',
            idea='Store the free places in an array indexed by the car type.',
            approach=r"""
**Count down.** The car type is the index into an array of free places. If the counter is positive, lower it and return true.

* Time: **O(1)** — per call.
* Space: **O(1)** — three counters.
""",
            code=r"""
class ParkingSystem {
    std::vector<int> free;

public:
    ParkingSystem(int big, int medium, int small) { free = {0, big, medium, small}; }

    bool addCar(int carType) {
        if (free[carType] == 0) return false;
        --free[carType];
        return true;
    }
};
""",
            trace=r"""
function run(f, C) {
  const N = ['big', 'medium', 'small'], g = f.slice(); const V = hl => A.arr('free: big, medium, small', g, { noIdx: true, hl }); A.step('One counter per size.', V({})); C.forEach(c => { const ok = g[c - 1] > 0; if (ok) g[c - 1]--; A.step(`A ${N[c - 1]} car: ${ok ? `parked, ${g[c - 1]} left` : 'no place is free'}.`, V({ [c - 1]: ok ? 'ok' : 'bad' }), A.text('Result', ok, ok ? 'ok' : 'bad')); });
}
A.scenario('No small places', '(1, 1, 0)', () => run([1, 1, 0], [1, 2, 3, 1]));
A.scenario('Two medium places', '(0, 2, 1)', () => run([0, 2, 1], [2, 2, 2, 3]));
""",
        ),
    ],
)
