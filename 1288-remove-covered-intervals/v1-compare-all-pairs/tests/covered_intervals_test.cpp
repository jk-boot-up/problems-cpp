#include "../src/covered_intervals.hpp"

#include "check.hpp"

static CoveredIntervals solution;

TEST(examples) {
    expectEqual(2, solution.removeCoveredIntervals({{1, 4}, {3, 6}, {2, 8}}));
    expectEqual(1, solution.removeCoveredIntervals({{1, 4}, {2, 3}}));
    expectEqual(1, solution.removeCoveredIntervals({{1, 2}, {1, 4}, {3, 4}}));
    expectEqual(2, solution.removeCoveredIntervals({{1, 3}, {3, 5}}));
}
