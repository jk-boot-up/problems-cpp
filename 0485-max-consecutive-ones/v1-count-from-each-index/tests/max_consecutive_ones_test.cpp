#include "../src/max_consecutive_ones.hpp"

#include "check.hpp"

static MaxConsecutiveOnes solution;

TEST(examples) {
    expectEqual(3, solution.findMaxConsecutiveOnes({1, 1, 0, 1, 1, 1}));
    expectEqual(2, solution.findMaxConsecutiveOnes({1, 0, 1, 1, 0, 1}));
    expectEqual(0, solution.findMaxConsecutiveOnes({0}));
}
