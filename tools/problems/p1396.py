"""1396. Design Underground System"""

PROBLEM = dict(
    num=1396,
    slug='design-underground-system',
    title='Design Underground System',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Implement `UndergroundSystem`:

* `checkIn(int id, string station, int t)` and `checkOut(int id, string station, int t)` — a customer can be checked in to one place at a
  time.
* `double getAverageTime(string start, string end)` — the average time of all completed trips from `start` to `end` (at least one exists).

**Example**
```
checkIn(45,"Leyton",3); checkIn(32,"Paradise",8); checkIn(27,"Leyton",10);
checkOut(45,"Waterloo",15); checkOut(27,"Waterloo",20); checkOut(32,"Cambridge",22);
getAverageTime("Paradise","Cambridge") → 14.0
getAverageTime("Leyton","Waterloo") → 11.0
```

**Constraints**
* Up to `2 * 10^4` calls; station names are 1–10 letters
""",
    test=r"""
TEST(example) {
    UndergroundSystem u;
    u.checkIn(45, "Leyton", 3);
    u.checkIn(32, "Paradise", 8);
    u.checkIn(27, "Leyton", 10);
    u.checkOut(45, "Waterloo", 15);
    u.checkOut(27, "Waterloo", 20);
    u.checkOut(32, "Cambridge", 22);
    expectNear(14.0, u.getAverageTime("Paradise", "Cambridge"), 1e-9);
    expectNear(11.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
    u.checkIn(10, "Leyton", 24);
    expectNear(11.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
    u.checkOut(10, "Waterloo", 38);
    expectNear(12.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
}

TEST(directionMatters) {
    UndergroundSystem u;
    u.checkIn(1, "A", 0);
    u.checkOut(1, "B", 5);
    u.checkIn(1, "B", 10);
    u.checkOut(1, "A", 30);
    expectNear(5.0, u.getAverageTime("A", "B"), 1e-9);
    expectNear(20.0, u.getAverageTime("B", "A"), 1e-9);
}
""",
    versions=[
        dict(
            name='List of all trips',
            idea='Store every finished trip and compute the average when it is asked for.',
            approach=r"""
**No preparation.** `checkOut` searches the open trip of the person from the end of the list. The average reads all trips. The single trips stay available, but only sums and counts are needed.

* Time: **O(P)** — for `checkOut` and `getAverageTime` with `P` trips so far; O(1) for `checkIn`.
* Space: **O(P)** — all trips.
""",
            code=r"""
class UndergroundSystem {
    struct Trip {
        int id = 0;
        int begin = 0;
        int end = -1;
        std::string from;
        std::string to;
    };

    std::vector<Trip*> trips;

public:
    void checkIn(int id, const std::string& stationName, int t) {
        Trip* trip = new Trip();
        trip->id = id;
        trip->from = stationName;
        trip->begin = t;
        trips.push_back(trip);
    }

    void checkOut(int id, const std::string& stationName, int t) {
        int i = std::ssize(trips) - 1;
        while (trips[i]->id != id) --i;
        trips[i]->to = stationName;
        trips[i]->end = t;
    }

    double getAverageTime(const std::string& startStation, const std::string& endStation) {
        long long total = 0, count = 0;
        for (Trip* trip : trips) {
            if (trip->end < 0 || trip->from != startStation || trip->to != endStation) continue;
            total += trip->end - trip->begin;
            ++count;
        }
        return static_cast<double>(total) / count;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(O) {
  const T = []; const V = (h = {}) => A.grid('person, from, in, to, out', T.length ? T : [['', '', '', '', '']], { hl: h }); A.step('No trip yet.', V()); const R = (i, c) => Object.fromEntries([0, 1, 2, 3, 4].map(k => [`${i},${k}`, c])); for (const [o, a, b, t] of O) { if (o === 'in') { T.push([a, b, t, '', '']); A.step(`Person ${a} enters at ${b}, time ${t}.`, V(R(T.length - 1, 'cur'))); } else if (o === 'out') { let i = T.length - 1; while (T[i][0] !== a) i--; T[i][3] = b; T[i][4] = t; A.step(`Person ${a} leaves at ${b}, time ${t}.`, V(R(i, 'ok'))); } else { const I = T.map((_, i) => i).filter(i => T[i][1] === a && T[i][3] === b), D = I.map(i => T[i][4] - T[i][2]), v = D.reduce((x, y) => x + y, 0) / D.length; A.step(`${a} to ${b}: ${D.length > 1 ? `(${D.join(' + ')}) / ${D.length}` : D[0]}${D.length > 1 ? ` = ${v}` : ''}.`, V(Object.assign({}, ...I.map(i => R(i, 'ok')))), A.text('Returned', v, 'ok')); } }
}
A.scenario('Three trips', 'Leyton, Paradise', () => run([['in', 45, 'Leyton', 3], ['in', 32, 'Paradise', 8], ['in', 27, 'Leyton', 10], ['out', 45, 'Waterloo', 15], ['out', 27, 'Waterloo', 20], ['out', 32, 'Cambridge', 22], ['avg', 'Paradise', 'Cambridge'], ['avg', 'Leyton', 'Waterloo']]));
""",
        ),
        dict(
            name='Two hash maps',
            idea='Remember each open trip by card id; on check-out, add the trip time to a running total for the station pair.',
            approach=r"""
**Two maps.** `open` maps a card id to its check-in station and time. On check-out, remove it and add the duration to `stats` for the key
`start + "," + end`, which holds a total and a count. The average is `total / count`. Both maps are `MyHashMap`.

* Time: **O(L)** — per call, for building and hashing the station key.
* Space: **O(P + S²)** — open trips and station pairs.
""",
            code=r"""
class UndergroundSystem {
    struct Trip {
        std::string station;
        int time;
    };

    struct Stats {
        long long total = 0;
        int trips = 0;
    };

    MyHashMap<int, Trip> open;
    MyHashMap<std::string, Stats> stats;

public:
    void checkIn(int id, const std::string& stationName, int t) { open[id] = {stationName, t}; }

    void checkOut(int id, const std::string& stationName, int t) {
        const Trip& trip = open.at(id);
        Stats& s = stats[trip.station + "," + stationName];
        s.total += t - trip.time;
        ++s.trips;
        open.erase(id);
    }

    double getAverageTime(const std::string& startStation, const std::string& endStation) {
        const Stats& s = stats.at(startStation + "," + endStation);
        return static_cast<double>(s.total) / s.trips;
    }
};
""",
            trace=r"""
function run(ops) {
  const open = new Map(), stats = new Map();
  const view = hl => [A.hashTable('open trips: id → (station, time)', new Map([...open].map(([k, v]) => [k, `${v[0]}@${v[1]}`])), { hl }), A.map('pair → total / count', Object.fromEntries([...stats].map(([k, v]) => [k, `${v[0]} / ${v[1]}`])))];
  A.step('One map for trips in progress, one for totals per (start, end) pair.', ...view());
  ops.forEach(([op, ...a]) => {
    if (op === 'in') { open.set(a[0], [a[1], a[2]]); A.step(`checkIn(${a[0]}, ${a[1]}, ${a[2]}).`, ...view(a[0])); }
    else if (op === 'out') { const [st, t0] = open.get(a[0]); open.delete(a[0]); const k = `${st},${a[1]}`, s = stats.get(k) || [0, 0]; s[0] += a[2] - t0; s[1]++; stats.set(k, s); A.step(`checkOut(${a[0]}, ${a[1]}, ${a[2]}): trip ${st} → ${a[1]} took ${a[2] - t0}. Add it to that pair.`, ...view()); }
    else { const s = stats.get(`${a[0]},${a[1]}`); A.step(`getAverageTime(${a[0]}, ${a[1]}) = ${s[0]} / ${s[1]} = ${(s[0] / s[1]).toFixed(1)}.`, ...view(), A.text('Returned', (s[0] / s[1]).toFixed(1), 'ok')); }
  });
}
A.scenario('Example', 'three trips', () => run([['in', 45, 'Leyton', 3], ['in', 32, 'Paradise', 8], ['in', 27, 'Leyton', 10], ['out', 45, 'Waterloo', 15], ['out', 27, 'Waterloo', 20], ['out', 32, 'Cambridge', 22], ['avg', 'Paradise', 'Cambridge'], ['avg', 'Leyton', 'Waterloo']]));
""",
        ),
    ],
)
