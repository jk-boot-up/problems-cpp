#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class EvenOddTree {
public:
    bool isEvenOddTree(TreeNode* root) {
        std::vector<int> last;
        return fits(root, 0, last);
    }

private:
    bool fits(TreeNode* node, int depth, std::vector<int>& last) {
        if (node == nullptr) return true;
        bool even = depth % 2 == 0;
        if (even == (node->val % 2 == 0)) return false;
        if (depth == std::ssize(last)) {
            last.push_back(node->val);
        } else {
            if (even ? node->val <= last[depth] : node->val >= last[depth]) return false;
            last[depth] = node->val;
        }
        return fits(node->left, depth + 1, last) && fits(node->right, depth + 1, last);
    }
};
