#include "../src/minimum_trip_time.hpp"

#include "check.hpp"

static MinimumTripTime solution;

TEST(examples) {
    expectEqual(3LL, solution.minimumTime({1, 2, 3}, 5));
    expectEqual(2LL, solution.minimumTime({2}, 1));
    expectEqual(1000000LL, solution.minimumTime({10000000, 1000}, 1000));
    expectEqual(25LL, solution.minimumTime({5, 10, 10}, 9));
}
