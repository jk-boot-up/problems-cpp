#include "../src/flip_three_to_ones.hpp"

#include "check.hpp"

static FlipThreeToOnes solution;

TEST(examples) {
    expectEqual(3, solution.minOperations({0, 1, 1, 1, 0, 0}));
    expectEqual(-1, solution.minOperations({0, 1, 1, 1}));
    expectEqual(0, solution.minOperations({1, 1, 1}));
    expectEqual(1, solution.minOperations({0, 0, 0}));
}
