#include "../src/left_right_differences.hpp"

#include "check.hpp"

static LeftRightDifferences solution;

TEST(examples) {
    expectEqual({15, 1, 11, 22}, solution.leftRightDifference({10, 4, 8, 3}));
    expectEqual({0}, solution.leftRightDifference({1}));
}
