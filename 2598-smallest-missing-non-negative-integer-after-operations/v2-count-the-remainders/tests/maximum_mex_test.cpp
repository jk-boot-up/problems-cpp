#include "../src/maximum_mex.hpp"

#include "check.hpp"

static MaximumMex solution;

TEST(examples) {
    expectEqual(4, solution.findSmallestInteger({1, -10, 7, 13, 6, 8}, 5));
    expectEqual(2, solution.findSmallestInteger({1, -10, 7, 13, 6, 8}, 7));
    expectEqual(3, solution.findSmallestInteger({5, 5, 5}, 1));
    expectEqual(0, solution.findSmallestInteger({1}, 2));
}
