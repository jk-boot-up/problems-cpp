#include "../src/sum_after_negations.hpp"

#include "check.hpp"

static SumAfterNegations solution;

TEST(examples) {
    expectEqual(5, solution.largestSumAfterKNegations({4, 2, 3}, 1));
    expectEqual(6, solution.largestSumAfterKNegations({3, -1, 0, 2}, 3));
    expectEqual(13, solution.largestSumAfterKNegations({2, -3, -1, 5, -4}, 2));
    expectEqual(3, solution.largestSumAfterKNegations({-2, -3, 2}, 3));
}
