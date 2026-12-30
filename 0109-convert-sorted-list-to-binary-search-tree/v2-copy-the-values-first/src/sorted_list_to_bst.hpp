#pragma once

#include <numeric>
#include <vector>

#include "list_node.hpp"
#include "tree_node.hpp"

class SortedListToBST {
public:
    TreeNode* sortedListToBST(ListNode* head) {
        std::vector<int> values;
        for (; head != nullptr; head = head->next) values.push_back(head->val);
        return build(values, 0, static_cast<int>(values.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& values, int from, int to) {
        if (from > to) return nullptr;
        int middle = std::midpoint(from, to);
        TreeNode* root = new TreeNode(values[middle]);
        root->left = build(values, from, middle - 1);
        root->right = build(values, middle + 1, to);
        return root;
    }
};
