#include "../src/wiggle_subsequence.hpp"

#include "check.hpp"

static WiggleSubsequence solution;

TEST(examples) {
    expectEqual(6, solution.wiggleMaxLength({1, 7, 4, 9, 2, 5}));
    expectEqual(7, solution.wiggleMaxLength({1, 17, 5, 10, 13, 15, 10, 5, 16, 8}));
    expectEqual(2, solution.wiggleMaxLength({1, 2, 3, 4, 5, 6, 7, 8, 9}));
    expectEqual(1, solution.wiggleMaxLength({0, 0}));
    expectEqual(1, solution.wiggleMaxLength({5}));
    expectEqual(3, solution.wiggleMaxLength({3, 3, 3, 2, 5}));
}
