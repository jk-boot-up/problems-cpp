"""1109. Corporate Flight Bookings"""

PROBLEM = dict(
    num=1109,
    slug='corporate-flight-bookings',
    title='Corporate Flight Bookings',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`bookings[i] = [first, last, seats]` reserves `seats` seats on each of the flights `first` to `last`. Return the total for each of the `n` flights.

**Example**
```
[[1,2,10],[2,3,20],[2,5,25]], n = 5 → [10,55,45,25,25]
[[1,2,10],[2,2,15]], n = 2          → [10,25]
```

**Constraints**
* up to `2 * 10^4` flights and bookings
""",
    test=r"""
static FlightBookings solution;

TEST(examples) {
    expectEqual({10, 55, 45, 25, 25}, solution.corpFlightBookings({{1, 2, 10}, {2, 3, 20}, {2, 5, 25}}, 5));
    expectEqual({10, 25}, solution.corpFlightBookings({{1, 2, 10}, {2, 2, 15}}, 2));
    expectEqual({0, 7, 0}, solution.corpFlightBookings({{2, 2, 7}}, 3));
}
""",
    versions=[
        dict(
            name='Add to every flight',
            idea='Go through all flights of each booking.',
            approach=r"""
**Brute force.** Long bookings touch many flights.

* Time: **O(n · b)** — up to `n` flights per booking.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class FlightBookings {
public:
    std::vector<int> corpFlightBookings(const std::vector<std::vector<int>>& bookings, int n) {
        std::vector<int> seats(n);
        for (const std::vector<int>& b : bookings)
            for (int f = b[0] - 1; f < b[1]; ++f) seats[f] += b[2];
        return seats;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(B, n) {
  const d = new Array(n).fill(0); let w = 0; A.step('No seats yet.', A.arr('seats', d)); for (const [f, l, s] of B) for (let i = f - 1; i < l; i++) { d[i] += s; w++; A.step(`Booking ${f} to ${l}: ${s} seats on flight ${i + 1}.`, A.arr('seats', d, { range: [f - 1, l - 1], hl: { [i]: 'cur' } }), A.vars({ additions: w })); } A.step('Totals for all flights.', A.arr('Result', d));
}
A.scenario('Overlapping bookings', '5 flights', () => run([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5));
""",
        ),
        dict(
            name='Record only the changes',
            idea='A booking changes the number of seats at its first flight and after its last.',
            approach=r"""
**Difference array.** Add `seats` at `first` and subtract them at `last + 1`. The prefix sums then give the total of each flight.

* Time: **O(n + b)** — two entries per booking, one pass over the flights.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class FlightBookings {
public:
    std::vector<int> corpFlightBookings(const std::vector<std::vector<int>>& bookings, int n) {
        std::vector<int> seats(n);
        for (const std::vector<int>& b : bookings) {
            seats[b[0] - 1] += b[2];
            if (b[1] < n) seats[b[1]] -= b[2];
        }
        for (int i = 1; i < n; ++i) seats[i] += seats[i - 1];
        return seats;
    }
};
""",
            trace=r"""
function run(B, n) {
  const d = new Array(n).fill(0); A.step('Record the changes from flight to flight.', A.arr('change', d)); for (const [f, l, s] of B) { d[f - 1] += s; const h = { [f - 1]: 'ok' }; if (l < n) { d[l] -= s; h[l] = 'bad'; } A.step(`Flights ${f} to ${l} with ${s} seats: +${s} at flight ${f}${l < n ? `, −${s} at flight ${l + 1}` : ''}.`, A.arr('change', d, { hl: h })); } for (let i = 1; i < n; i++) { d[i] += d[i - 1]; A.step(`Flight ${i + 1}: ${d[i]} seats.`, A.arr('running sum', d, { range: [0, i], hl: { [i]: 'cur' } })); } A.step('Totals for all flights.', A.arr('Result', d));
}
A.scenario('Overlapping bookings', '5 flights', () => run([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5));
A.scenario('Gap in between', '6 flights', () => run([[1, 2, 5], [5, 6, 8], [2, 2, 4]], 6));
""",
        ),
    ],
)
