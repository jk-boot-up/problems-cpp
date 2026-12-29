#include "../src/tree_from_pre_post.hpp"

#include <vector>

#include "../src/tree_node.hpp"
#include "check.hpp"

static TreeFromPrePost solution;

static void orders(TreeNode* n, std::vector<int>& pre, std::vector<int>& post) {
    if (n == nullptr) return;
    pre.push_back(n->val);
    orders(n->left, pre, post);
    orders(n->right, pre, post);
    post.push_back(n->val);
}

static void check(const std::vector<int>& pre, const std::vector<int>& post) {
    std::vector<int> a;
    std::vector<int> b;
    orders(solution.constructFromPrePost(pre, post), a, b);
    expectEqual(pre, a);
    expectEqual(post, b);
}

TEST(examples) {
    check({1, 2, 4, 5, 3, 6, 7}, {4, 5, 2, 6, 7, 3, 1});
    check({1}, {1});
    check({2, 1, 3}, {3, 1, 2});
    check({1, 2, 3, 4, 5}, {3, 4, 2, 5, 1});
}
