#include "../src/flatten_tree.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static FlattenTree solution;

TEST(example) {
    TreeNode* root = TreeNode::of({1, 2, 5, 3, 4, null, 6});
    solution.flatten(root);
    expectEqual({1, std::nullopt, 2, std::nullopt, 3, std::nullopt, 4, std::nullopt, 5, std::nullopt, 6},
                TreeNode::toList(root));
}

TEST(empty) { solution.flatten(nullptr); }

TEST(leftOnly) {
    TreeNode* root = TreeNode::of({1, 2});
    solution.flatten(root);
    expectEqual({1, std::nullopt, 2}, TreeNode::toList(root));
}
