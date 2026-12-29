#include "../src/best_team.hpp"

#include "check.hpp"

static BestTeam solution;

TEST(examples) {
    expectEqual(34, solution.bestTeamScore({1, 3, 5, 10, 15}, {1, 2, 3, 4, 5}));
    expectEqual(16, solution.bestTeamScore({4, 5, 6, 5}, {2, 1, 2, 1}));
    expectEqual(6, solution.bestTeamScore({1, 2, 3, 5}, {8, 9, 10, 1}));
    expectEqual(20, solution.bestTeamScore({5, 5, 5, 5}, {3, 1, 2, 1}));
}
