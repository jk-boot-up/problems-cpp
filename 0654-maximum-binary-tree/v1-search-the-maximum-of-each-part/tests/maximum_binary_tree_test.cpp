#include "../src/maximum_binary_tree.hpp"

#include <optional>

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumBinaryTree solution;

TEST(examples) {
    expectEqual({6, 3, 5, std::nullopt, 2, 0, std::nullopt, std::nullopt, 1},
                TreeNode::toList(solution.constructMaximumBinaryTree({3, 2, 1, 6, 0, 5})));
    expectEqual({3, std::nullopt, 2, std::nullopt, 1},
                TreeNode::toList(solution.constructMaximumBinaryTree({3, 2, 1})));
}
