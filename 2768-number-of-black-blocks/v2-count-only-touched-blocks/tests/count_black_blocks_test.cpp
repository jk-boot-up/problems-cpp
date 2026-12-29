#include "../src/count_black_blocks.hpp"

#include "check.hpp"

static CountBlackBlocks solution;

TEST(examples) {
    expectEqual({3, 1, 0, 0, 0}, solution.countBlackBlocks(3, 3, {{0, 0}}));
    expectEqual({0, 2, 2, 0, 0}, solution.countBlackBlocks(3, 3, {{0, 0}, {1, 1}, {0, 2}}));
    expectEqual({0, 0, 0, 0, 1}, solution.countBlackBlocks(2, 2, {{0, 0}, {1, 1}, {0, 1}, {1, 0}}));
    expectEqual({12, 0, 0, 0, 0}, solution.countBlackBlocks(4, 5, {}));
}
