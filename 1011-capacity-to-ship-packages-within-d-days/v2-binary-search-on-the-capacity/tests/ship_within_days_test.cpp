#include "../src/ship_within_days.hpp"

#include "check.hpp"

static ShipWithinDays solution;

TEST(examples) {
    expectEqual(15, solution.shipWithinDays({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, 5));
    expectEqual(6, solution.shipWithinDays({3, 2, 2, 4, 1, 4}, 3));
    expectEqual(3, solution.shipWithinDays({1, 2, 3, 1, 1}, 4));
    expectEqual(9, solution.shipWithinDays({9}, 1));
}
