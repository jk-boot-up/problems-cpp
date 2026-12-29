#pragma once

#include <deque>

#include "tree_node.hpp"

class LeafSimilarTrees {
public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        std::deque<TreeNode*> a = {root1};
        std::deque<TreeNode*> b = {root2};
        while (!a.empty() && !b.empty())
            if (nextLeaf(a) != nextLeaf(b)) return false;
        return a.empty() && b.empty();
    }

private:
    int nextLeaf(std::deque<TreeNode*>& stack) {
        while (true) {
            TreeNode* node = stack.front();
            stack.pop_front();
            if (node->left == nullptr && node->right == nullptr) return node->val;
            if (node->right != nullptr) stack.push_front(node->right);
            if (node->left != nullptr) stack.push_front(node->left);
        }
    }
};
