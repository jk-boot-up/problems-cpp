#include "../src/kth_missing_positive.hpp"

#include "check.hpp"

static KthMissingPositive solution;

TEST(examples) {
    expectEqual(9, solution.findKthPositive({2, 3, 4, 7, 11}, 5));
    expectEqual(6, solution.findKthPositive({1, 2, 3, 4}, 2));
    expectEqual(1, solution.findKthPositive({5}, 1));
    expectEqual(6, solution.findKthPositive({5}, 5));
}
