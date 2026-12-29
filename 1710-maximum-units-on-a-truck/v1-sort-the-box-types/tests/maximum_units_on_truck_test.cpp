#include "../src/maximum_units_on_truck.hpp"

#include "check.hpp"

static MaximumUnitsOnTruck solution;

TEST(examples) {
    expectEqual(8, solution.maximumUnits({{1, 3}, {2, 2}, {3, 1}}, 4));
    expectEqual(91, solution.maximumUnits({{5, 10}, {2, 5}, {4, 7}, {3, 9}}, 10));
    expectEqual(10, solution.maximumUnits({{1, 3}, {2, 2}, {3, 1}}, 100));
}
