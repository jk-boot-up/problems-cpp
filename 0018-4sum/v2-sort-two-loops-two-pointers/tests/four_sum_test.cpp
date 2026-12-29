#include "../src/four_sum.hpp"

#include "check.hpp"

static FourSum solution;

TEST(examples) {
    expectEqual({{-2, -1, 1, 2}, {-2, 0, 0, 2}, {-1, 0, 0, 1}}, solution.fourSum({1, 0, -1, 0, -2, 2}, 0));
    expectEqual({{2, 2, 2, 2}}, solution.fourSum({2, 2, 2, 2, 2}, 8));
}

TEST(overflow) { expectEqual({}, solution.fourSum({1000000000, 1000000000, 1000000000, 1000000000}, -294967296)); }
