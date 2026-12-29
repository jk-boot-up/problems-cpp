#include "../src/ways_to_split.hpp"

#include "check.hpp"

static WaysToSplit solution;

TEST(examples) {
    expectEqual(2, solution.waysToSplitArray({10, 4, -8, 7}));
    expectEqual(2, solution.waysToSplitArray({2, 3, 1, 0}));
    expectEqual(0, solution.waysToSplitArray({1, 2}));
}
