#include "../src/trim_bst.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static TrimBST solution;

TEST(examples) {
    expectEqual({1, std::nullopt, 2}, TreeNode::toList(solution.trimBST(TreeNode::of({1, 0, 2}), 1, 2)));
    expectEqual({3, 2, std::nullopt, 1},
                TreeNode::toList(solution.trimBST(TreeNode::of({3, 0, 4, null, 2, null, null, 1}), 1, 3)));
}
