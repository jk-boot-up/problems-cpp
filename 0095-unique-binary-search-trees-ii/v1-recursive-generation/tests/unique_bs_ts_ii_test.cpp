#include "../src/unique_bs_ts_ii.hpp"

#include <iterator>
#include <optional>
#include <set>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static UniqueBSTsII solution;

TEST(three) {
    std::set<std::vector<std::optional<int>>> shapes;
    for (TreeNode* t : solution.generateTrees(3)) shapes.insert(TreeNode::toList(t));
    expectEqual({{1, null, 2, null, 3}, {1, null, 3, 2}, {2, 1, 3}, {3, 1, null, null, 2}, {3, 2, null, 1}}, shapes);
}

TEST(catalanCounts) {
    expectEqual(1, std::ssize(solution.generateTrees(1)));
    expectEqual(14, std::ssize(solution.generateTrees(4)));
}
