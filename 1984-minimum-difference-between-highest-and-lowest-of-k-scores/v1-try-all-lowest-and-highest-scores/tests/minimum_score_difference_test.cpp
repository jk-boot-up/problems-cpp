#include "../src/minimum_score_difference.hpp"

#include "check.hpp"

static MinimumScoreDifference solution;

TEST(examples) {
    expectEqual(0, solution.minimumDifference({90}, 1));
    expectEqual(2, solution.minimumDifference({9, 4, 1, 7}, 2));
    expectEqual(5, solution.minimumDifference({9, 4, 1, 7}, 3));
}
