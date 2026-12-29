#include "../src/largest_value_per_row.hpp"

#include <climits>

#include "../src/tree_node.hpp"
#include "check.hpp"

static LargestValuePerRow solution;

TEST(examples) {
    expectEqual({1, 3, 9}, solution.largestValues(TreeNode::of({1, 3, 2, 5, 3, null, 9})));
    expectEqual({1, 3}, solution.largestValues(TreeNode::of({1, 2, 3})));
    expectEqual({}, solution.largestValues(nullptr));
    expectEqual({INT_MIN}, solution.largestValues(TreeNode::of({INT_MIN})));
}
