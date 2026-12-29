#include "../src/maximum_absolute_sum.hpp"

#include "check.hpp"

static MaximumAbsoluteSum solution;

TEST(examples) {
    expectEqual(5, solution.maxAbsoluteSum({1, -3, 2, 3, -4}));
    expectEqual(8, solution.maxAbsoluteSum({2, -5, 1, -4, 3, -2}));
    expectEqual(0, solution.maxAbsoluteSum({0}));
    expectEqual(3, solution.maxAbsoluteSum({-1, -2}));
}
