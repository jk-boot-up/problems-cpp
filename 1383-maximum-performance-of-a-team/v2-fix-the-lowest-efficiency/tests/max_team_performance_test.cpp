#include "../src/max_team_performance.hpp"

#include "check.hpp"

static MaxTeamPerformance solution;

TEST(examples) {
    expectEqual(60, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 2));
    expectEqual(68, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 3));
    expectEqual(72, solution.maxPerformance(6, {2, 10, 3, 1, 5, 8}, {5, 4, 3, 9, 7, 2}, 4));
}
