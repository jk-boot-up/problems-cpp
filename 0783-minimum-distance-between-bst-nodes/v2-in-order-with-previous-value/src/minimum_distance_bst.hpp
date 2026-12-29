#pragma once

#include <algorithm>
#include <climits>
#include <optional>
#include <stack>

#include "tree_node.hpp"

class MinimumDistanceBST {
public:
    int minDiffInBST(TreeNode* root) {
        std::stack<TreeNode*> stack;
        TreeNode* cur = root;
        std::optional<int> prev = std::nullopt;
        int best = INT_MAX;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            if (prev.has_value()) best = std::min(best, cur->val - (*prev));
            prev = cur->val;
            cur = cur->right;
        }
        return best;
    }
};
