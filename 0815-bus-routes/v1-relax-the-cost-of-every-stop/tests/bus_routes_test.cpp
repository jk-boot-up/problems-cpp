#include "../src/bus_routes.hpp"

#include "check.hpp"

static BusRoutes solution;

TEST(examples) {
    expectEqual(2, solution.numBusesToDestination({{1, 2, 7}, {3, 6, 7}}, 1, 6));
    expectEqual(-1, solution.numBusesToDestination({{7, 12}, {4, 5, 15}, {6}, {15, 19}, {9, 12, 13}}, 15, 12));
    expectEqual(0, solution.numBusesToDestination({{1, 2}}, 5, 5));
    expectEqual(3, solution.numBusesToDestination({{1, 2}, {2, 3}, {3, 4}}, 1, 4));
}
