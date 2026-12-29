#pragma once

#include <algorithm>
#include <stack>
#include <utility>

#include "tree_node.hpp"

class CountGoodNodes {
    struct Entry {
        TreeNode* node;
        int largest;
    };

public:
    int goodNodes(TreeNode* root) {
        std::stack<Entry> stack;
        stack.push(Entry{root, root->val});
        int good = 0;
        while (!stack.empty()) {
            Entry e = std::move(stack.top());
            stack.pop();
            if (e.node->val >= e.largest) ++good;
            int largest = std::max(e.largest, e.node->val);
            if (e.node->right != nullptr) stack.push(Entry{e.node->right, largest});
            if (e.node->left != nullptr) stack.push(Entry{e.node->left, largest});
        }
        return good;
    }
};
