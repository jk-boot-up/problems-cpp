#include "../src/interval_intersections.hpp"

#include "check.hpp"

static IntervalIntersections solution;

TEST(examples) {
    expectEqual(
        {{1, 2}, {5, 5}, {8, 10}, {15, 23}, {24, 24}, {25, 25}},
        solution.intervalIntersection({{0, 2}, {5, 10}, {13, 23}, {24, 25}}, {{1, 5}, {8, 12}, {15, 24}, {25, 26}}));
    expectEqual({}, solution.intervalIntersection({{1, 3}, {5, 9}}, {}));
    expectEqual({{3, 5}, {9, 10}}, solution.intervalIntersection({{1, 20}}, {{3, 5}, {9, 10}}));
}
