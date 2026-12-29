#include "../src/nice_pairs.hpp"

#include "check.hpp"

static NicePairs solution;

TEST(examples) {
    expectEqual(2, solution.countNicePairs({42, 11, 1, 97}));
    expectEqual(4, solution.countNicePairs({13, 10, 35, 24, 76}));
    expectEqual(0, solution.countNicePairs({12}));
}
