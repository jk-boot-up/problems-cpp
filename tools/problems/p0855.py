"""855. Exam Room"""

PROBLEM = dict(
    num=855,
    slug='exam-room',
    title='Exam Room',
    diff='Medium',
    topic='Design',
    spec=r"""
A room has seats `0` to `n - 1` in a row. `seat()` puts a student on the seat with the largest distance to the closest person (lowest number on ties; seat 0 if the room is empty) and returns it. `leave(p)` frees seat `p`.

**Example**
```
n = 10: seat() → 0, seat() → 9, seat() → 4, seat() → 2, leave(4), seat() → 5
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` calls
""",
    test=r"""
TEST(examples) {
    ExamRoom r(10);
    expectEqual(0, r.seat());
    expectEqual(9, r.seat());
    expectEqual(4, r.seat());
    expectEqual(2, r.seat());
    r.leave(4);
    expectEqual(5, r.seat());
    ExamRoom q(4);
    expectEqual(0, q.seat());
    expectEqual(3, q.seat());
    expectEqual(1, q.seat());
    expectEqual(2, q.seat());
    q.leave(1);
    q.leave(3);
    expectEqual(1, q.seat());
}
""",
    versions=[
        dict(
            name='Scan the sorted students',
            idea='Keep the taken seats sorted and compare all gaps for each new student.',
            approach=r"""
**Direct search.** Seat 0 has the distance of the first student, the last seat that of the last student, and between two neighbours the middle seat is best. Take the first largest.

* Time: **O(s)** — per call, `s` students in the room.
* Space: **O(s)** — the list of students.
""",
            code=r"""
class ExamRoom {
    int n;
    std::vector<int> students;

public:
    explicit ExamRoom(int n) : n(n) {}

    int seat() {
        if (students.empty()) {
            students.push_back(0);
            return 0;
        }
        int best = students.front(), seat = 0, at = 0;
        for (int i = 1; i < std::ssize(students); ++i) {
            int d = (students[i] - students[i - 1]) / 2;
            if (d > best) {
                best = d;
                seat = students[i - 1] + d;
                at = i;
            }
        }
        if (n - 1 - students.back() > best) {
            seat = n - 1;
            at = std::ssize(students);
        }
        students.insert(students.begin() + at, seat);
        return seat;
    }

    void leave(int p) { std::erase(students, p); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, ops) {
  const S = [], V = h => A.arr('seats', [...Array(n).keys()].map(i => (S.includes(i) ? '●' : '')), { hl: h || {} }); A.step('Compare all gaps for each new student.', V()); for (const o of ops) { if (o !== 'seat') { S.splice(S.indexOf(o), 1); A.step(`leave(${o}).`, V()); continue; } const c = []; if (!S.length) c.push([0, n]); else { c.push([0, S[0]]); S.slice(1).forEach((x, i) => { const d = (x - S[i]) >> 1; c.push([S[i] + d, d]); }); c.push([n - 1, n - 1 - S.at(-1)]); } const b = c.reduce((x, y) => (y[1] > x[1] ? y : x)); S.push(b[0]); S.sort((x, y) => x - y); A.step(`seat(): candidates ${c.filter(x => x[1]).map(x => `${x[0]} (distance ${x[1]})`).join(', ')}. Take ${b[0]}.`, V({ [b[0]]: 'ok' })); }
}
A.scenario('Ten seats', 'five students, one leaves', () => run(10, ['seat', 'seat', 'seat', 'seat', 4, 'seat']));
""",
        ),
        dict(
            name='Gaps in a sorted set',
            idea='Keep all free gaps ordered by the distance they offer, so that the best seat is always the first entry.',
            approach=r"""
**Order the gaps.** A gap `(a, b)` lies between two students, with -1 and `n` as imaginary borders. Its best distance is `(b - a) / 2`, or the full width at a border. A `std::set` sorts gaps by distance, then by position. `seat` splits the first gap; `leave` joins the two gaps around the seat, which are found through a sorted set of students.

* Time: **O(log s)** — per call, `s` students in the room.
* Space: **O(s)** — students and gaps.
""",
            code=r"""
class ExamRoom {
    /** Free seats between two students; from = -1 and to = n stand for the walls. */
    struct Gap {
        int distance;
        int from;
        int to;

        /** Largest distance first, then the smallest seat. */
        bool operator<(const Gap& o) const { return distance != o.distance ? distance > o.distance : from < o.from; }
    };

    int n;
    std::set<int> students;
    std::set<Gap> gaps;

public:
    explicit ExamRoom(int n) : n(n) { gaps.insert(gap(-1, n)); }

    int seat() {
        Gap g = *gaps.begin();
        gaps.erase(gaps.begin());
        int p = g.from == -1 ? 0 : g.to == n ? n - 1 : (g.from + g.to) / 2;
        gaps.insert(gap(g.from, p));
        gaps.insert(gap(p, g.to));
        students.insert(p);
        return p;
    }

    void leave(int p) {
        auto at = students.find(p);
        int left = at == students.begin() ? -1 : *std::prev(at);
        int right = std::next(at) == students.end() ? n : *std::next(at);
        students.erase(at);
        gaps.erase(gap(left, p));
        gaps.erase(gap(p, right));
        gaps.insert(gap(left, right));
    }

private:
    Gap gap(int from, int to) const {
        int distance = from == -1 && to == n ? n : from == -1 ? to : to == n ? n - 1 - from : (to - from) / 2;
        return {distance, from, to};
    }
};
""",
            trace=r"""
function run(n, ops) {
  const S = []; const G = () => { const p = [-1, ...S, n]; return p.slice(1).map((b, i) => { const a = p[i]; return { a, b, d: a < 0 && b === n ? n : a < 0 ? b : b === n ? n - 1 - a : (b - a) >> 1 }; }).filter(g => g.b - g.a > 1).sort((x, y) => y.d - x.d || x.a - y.a); }; const V = h => [A.arr('seats', [...Array(n).keys()].map(i => (S.includes(i) ? '●' : '')), { hl: h === undefined ? {} : { [h]: 'ok' } }), A.arr('gaps: seats, distance', G().map(g => `${g.a + 1}–${g.b - 1}: ${g.d}`), { noIdx: true, hl: { 0: 'cur' } })]; A.step('One free gap: the whole row.', V()); for (const o of ops) { if (o === 'seat') { const g = G()[0], p = g.a < 0 ? 0 : g.b === n ? n - 1 : (g.a + g.b) >> 1; S.push(p); S.sort((x, y) => x - y); A.step(`seat(): the best gap was ${g.a + 1}–${g.b - 1}. Take seat ${p}.`, V(p)); } else { S.splice(S.indexOf(o), 1); A.step(`leave(${o}): the gaps on both sides become one.`, V()); } }
}
A.scenario('Ten seats', 'five students, one leaves', () => run(10, ['seat', 'seat', 'seat', 'seat', 4, 'seat']));
A.scenario('Nearly full', 'four seats', () => run(4, ['seat', 'seat', 'seat', 'seat', 1, 'seat']));
""",
        ),
    ],
)
