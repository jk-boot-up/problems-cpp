#include "../src/maximum_subsequence_score.hpp"

#include "check.hpp"

static MaximumSubsequenceScore solution;

TEST(examples) {
    expectEqual(12, solution.maxScore({1, 3, 3, 2}, {2, 1, 3, 4}, 3));
    expectEqual(30, solution.maxScore({4, 2, 3, 1, 1}, {7, 5, 10, 9, 6}, 1));
}
