"""1386. Cinema Seat Allocation"""

PROBLEM = dict(
    num=1386,
    slug='cinema-seat-allocation',
    title='Cinema Seat Allocation',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Each of `n` rows has seats 1 to 10 with aisles after seats 3 and 7. A group of four needs seats 2–5, 6–9 or 4–7 of one row. Return how many groups fit at most, given the reserved seats `[row, seat]`.

**Example**
```
n = 3, [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]] → 4
n = 2, [[2,1],[1,8],[2,6]]                    → 2
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` reserved seats
""",
    test=r"""
static CinemaSeats solution;

TEST(examples) {
    expectEqual(4, solution.maxNumberOfFamilies(3, {{1, 2}, {1, 3}, {1, 8}, {2, 6}, {3, 1}, {3, 10}}));
    expectEqual(2, solution.maxNumberOfFamilies(2, {{2, 1}, {1, 8}, {2, 6}}));
    expectEqual(4, solution.maxNumberOfFamilies(4, {{4, 3}, {1, 4}, {4, 6}, {1, 7}}));
    expectEqual(1999999999, solution.maxNumberOfFamilies(1000000000, {{5, 5}}));
}
""",
    versions=[
        dict(
            name='Sort the reservations',
            idea='Sort by row, then test the three blocks for each run of equal rows.',
            approach=r"""
**Groups of equal rows.** After sorting, the reservations of a row are neighbours. For each run, note which blocks are hit, seat by seat, and add the difference to two groups per row.

* Time: **O(r log r)** — sorting `r` reservations.
* Space: **O(r)** — the sorted copy.
""",
            code=r"""
class CinemaSeats {
public:
    int maxNumberOfFamilies(int n, const std::vector<std::vector<int>>& reservedSeats) {
        std::vector<std::vector<int>> seats = reservedSeats;
        std::stable_sort(seats.begin(), seats.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int groups = 2 * n;
        for (int i = 0; i < std::ssize(seats);) {
            bool left = true, middle = true, right = true;
            for (int row = seats[i][0]; i < std::ssize(seats) && seats[i][0] == row; ++i) {
                int s = seats[i][1];
                if (s >= 2 && s <= 5) left = false;
                if (s >= 4 && s <= 7) middle = false;
                if (s >= 6 && s <= 9) right = false;
            }
            if (left && right) continue;
            groups -= left || right || middle ? 1 : 2;
        }
        return groups;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(n, R) {
  const S = R.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), L = S.map(s => `${s[0]}: ${s[1]}`); let g = 2 * n; A.step('Sort the reserved seats by row (row: seat).', A.arr('reserved', L, { noIdx: true }), A.vars({ groups: g })); for (let i = 0; i < S.length;) { const f = i, r = S[i][0]; let l = true, m = true, q = true; for (; i < S.length && S[i][0] === r; i++) { const s = S[i][1]; if (s >= 2 && s <= 5) l = false; if (s >= 4 && s <= 7) m = false; if (s >= 6 && s <= 9) q = false; } const x = l && q ? 0 : l || q || m ? 1 : 2; g -= x; A.step(`Row ${r}: 2–5 ${l ? 'free' : 'hit'}, 4–7 ${m ? 'free' : 'hit'}, 6–9 ${q ? 'free' : 'hit'}. ${x ? `${x} group${x > 1 ? 's' : ''} fewer` : 'Both groups still fit'}.`, A.arr('reserved', L, { noIdx: true, range: [f, i - 1] }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Three rows', '6 reserved seats', () => run(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]));
""",
        ),
        dict(
            name='Bit mask per row',
            idea='Only rows with reservations need a look; three masks test the possible places for a group.',
            approach=r"""
**Start with two groups per row.** Rows without reservations hold two groups. For the others, collect the reserved seats as bits. If 2–5 and 6–9 are free, two groups fit; if any of the three blocks is free, one; otherwise none.

* Time: **O(r)** — `r` reserved seats.
* Space: **O(r)** — a mask for each row that occurs.
""",
            code=r"""
class CinemaSeats {
public:
    int maxNumberOfFamilies(int n, const std::vector<std::vector<int>>& reservedSeats) {
        MyHashMap<int, int> reserved;  // row -> bit mask of its reserved seats
        for (const std::vector<int>& s : reservedSeats) reserved[s[0]] |= 1 << s[1];
        const int left = 0b0000111100, right = 0b1111000000, middle = 0b0011110000;
        int groups = 2 * (n - static_cast<int>(reserved.size()));
        for (int row : reserved.values()) {
            bool l = (row & left) == 0, r = (row & right) == 0;
            if (l && r) groups += 2;
            else if (l || r || (row & middle) == 0) ++groups;
        }
        return groups;
    }
};
""",
            trace=r"""
function run(n, R) {
  const G = [...Array(n)].map(() => new Array(10).fill('')); R.forEach(([r, s]) => (G[r - 1][s - 1] = '✕')); const D = {}; let g = 0; A.step('✕ marks reserved seats. Possible places are seats 2–5, 6–9 and 4–7.', A.grid('cinema (columns are seats 1 to 10)', G)); for (let r = 0; r < n; r++) { const f = (a, b) => G[r].slice(a - 1, b).every(x => !x), P = f(2, 5) && f(6, 9) ? [[2, 5], [6, 9]] : f(2, 5) ? [[2, 5]] : f(6, 9) ? [[6, 9]] : f(4, 7) ? [[4, 7]] : []; P.forEach(([a, b], k) => { for (let s = a; s <= b; s++) D[`${r},${s - 1}`] = k ? 'alt' : 'ok'; }); g += P.length; A.step(`Row ${r + 1}: ${P.length ? P.map(p => `seats ${p.join('–')}`).join(' and ') : 'no block is free'}.`, A.grid('cinema (columns are seats 1 to 10)', G, { hl: D }), A.vars({ groups: g })); } A.step(`${g} groups.`, A.text('Result', g, 'ok'));
}
A.scenario('Three rows', '6 reserved seats', () => run(3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]));
A.scenario('A full row', '5 reserved seats', () => run(3, [[1, 5], [1, 6], [2, 3], [2, 8], [3, 10]]));
""",
        ),
    ],
)
