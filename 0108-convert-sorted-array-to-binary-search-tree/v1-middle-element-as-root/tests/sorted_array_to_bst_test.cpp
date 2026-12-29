#include "../src/sorted_array_to_bst.hpp"

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static SortedArrayToBST solution;

static int height(TreeNode* n) {
    if (n == nullptr) return 0;
    int l = height(n->left), r = height(n->right);
    if (l < 0 || r < 0 || std::abs(l - r) > 1) return -1;
    return 1 + std::max(l, r);
}

static void inorder(TreeNode* n, std::vector<int>& out) {
    if (n == nullptr) return;
    inorder(n->left, out);
    out.push_back(n->val);
    inorder(n->right, out);
}

TEST(balancedAndSorted) {
    std::vector<int> nums = {-10, -3, 0, 5, 9};
    TreeNode* root = solution.sortedArrayToBST(nums);
    expectTrue(height(root) > 0);
    std::vector<int> values;
    inorder(root, values);
    expectEqual({-10, -3, 0, 5, 9}, values);
}

TEST(large) {
    std::vector<int> nums(1000);
    for (int i = 0; i < std::ssize(nums); ++i) nums[i] = i;
    expectEqual(10, height(solution.sortedArrayToBST(nums)));
}
