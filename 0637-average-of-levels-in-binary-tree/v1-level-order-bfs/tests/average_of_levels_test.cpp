#include "../src/average_of_levels.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static AverageOfLevels solution;

TEST(example) { expectEqual({3.0, 14.5, 11.0}, solution.averageOfLevels(TreeNode::of({3, 9, 20, null, null, 15, 7}))); }

TEST(noOverflow) {
    expectEqual({2147483647.0, 2147483647.0},
                solution.averageOfLevels(TreeNode::of({2147483647, 2147483647, 2147483647})));
}
