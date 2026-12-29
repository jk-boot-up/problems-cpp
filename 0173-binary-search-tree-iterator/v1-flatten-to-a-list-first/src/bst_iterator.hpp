#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class BSTIterator {
    std::vector<int> values;
    int index = 0;

public:
    explicit BSTIterator(TreeNode* root) { inorder(root); }

private:
    void inorder(TreeNode* n) {
        if (n == nullptr) return;
        inorder(n->left);
        values.push_back(n->val);
        inorder(n->right);
    }

public:
    int next() { return values[index++]; }

    bool hasNext() { return index < std::ssize(values); }
};
