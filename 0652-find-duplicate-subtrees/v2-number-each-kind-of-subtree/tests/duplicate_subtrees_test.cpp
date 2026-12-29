#include "../src/duplicate_subtrees.hpp"

#include <algorithm>
#include <optional>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static DuplicateSubtrees solution;

/** The duplicate subtrees in level-order notation, in a fixed order. */
static std::vector<std::vector<std::optional<int>>> solve(const std::vector<std::optional<int>>& tree) {
    std::vector<std::vector<std::optional<int>>> out;
    for (TreeNode* n : solution.findDuplicateSubtrees(TreeNode::of(tree))) out.push_back(TreeNode::toList(n));
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({{2, 4}, {4}}, solve({1, 2, 3, 4, null, 2, 4, null, null, 4}));
    expectEqual({{1}}, solve({2, 1, 1}));
    expectEqual({{2, 3}, {3}}, solve({2, 2, 2, 3, null, 3, null}));
    expectEqual({}, solve({1, 2, 3}));
}
