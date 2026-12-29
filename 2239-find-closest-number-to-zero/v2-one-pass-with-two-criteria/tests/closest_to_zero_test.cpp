#include "../src/closest_to_zero.hpp"

#include "check.hpp"

static ClosestToZero solution;

TEST(examples) {
    expectEqual(1, solution.findClosestNumber({-4, -2, 1, 4, 8}));
    expectEqual(1, solution.findClosestNumber({2, -1, 1}));
    expectEqual(-3, solution.findClosestNumber({-3, 5, -7}));
}
