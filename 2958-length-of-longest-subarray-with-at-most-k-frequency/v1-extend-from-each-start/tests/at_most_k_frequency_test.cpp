#include "../src/at_most_k_frequency.hpp"

#include "check.hpp"

static AtMostKFrequency solution;

TEST(examples) {
    expectEqual(6, solution.maxSubarrayLength({1, 2, 3, 1, 2, 3, 1, 2}, 2));
    expectEqual(2, solution.maxSubarrayLength({1, 2, 1, 2, 1, 2, 1, 2}, 1));
    expectEqual(4, solution.maxSubarrayLength({5, 5, 5, 5, 5, 5, 5}, 4));
}
