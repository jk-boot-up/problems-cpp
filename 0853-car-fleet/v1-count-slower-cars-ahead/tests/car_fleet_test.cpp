#include "../src/car_fleet.hpp"

#include "check.hpp"

static CarFleet solution;

TEST(examples) {
    expectEqual(3, solution.carFleet(12, {10, 8, 0, 5, 3}, {2, 4, 1, 1, 3}));
    expectEqual(1, solution.carFleet(10, {3}, {3}));
    expectEqual(1, solution.carFleet(100, {0, 2, 4}, {4, 2, 1}));
}
