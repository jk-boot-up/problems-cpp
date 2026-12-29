#include "../src/reaching_points.hpp"

#include "check.hpp"

static ReachingPoints solution;

TEST(examples) {
    expectTrue(solution.reachingPoints(1, 1, 3, 5));
    expectFalse(solution.reachingPoints(1, 1, 2, 2));
    expectTrue(solution.reachingPoints(1, 1, 1, 1));
    expectTrue(solution.reachingPoints(3, 3, 12, 9));
    expectFalse(solution.reachingPoints(9, 5, 12, 8));
    expectTrue(solution.reachingPoints(1, 2, 999, 2));
}
