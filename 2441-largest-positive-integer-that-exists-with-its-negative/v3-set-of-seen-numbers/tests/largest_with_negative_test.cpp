#include "../src/largest_with_negative.hpp"

#include "check.hpp"

static LargestWithNegative solution;

TEST(examples) {
    expectEqual(3, solution.findMaxK({-1, 2, -3, 3}));
    expectEqual(7, solution.findMaxK({-1, 10, 6, 7, -7, 1}));
    expectEqual(-1, solution.findMaxK({-10, 8, 6, 7, -2, -3}));
    expectEqual(1, solution.findMaxK({1, 1, -1}));
}
