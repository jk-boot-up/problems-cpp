#include "../src/window_x_sum.hpp"

#include "check.hpp"

static WindowXSum solution;

TEST(examples) {
    expectEqual({6, 10, 12}, solution.findXSum({1, 1, 2, 2, 3, 4, 2, 3}, 6, 2));
    expectEqual({11, 15, 15, 15, 12}, solution.findXSum({3, 8, 7, 8, 7, 5}, 2, 2));
    expectEqual({5}, solution.findXSum({5}, 1, 1));
    expectEqual({4, 3, 5}, solution.findXSum({2, 2, 1, 3, 5}, 3, 1));
}
