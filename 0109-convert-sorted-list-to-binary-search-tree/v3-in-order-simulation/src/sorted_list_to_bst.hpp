#pragma once

#include <numeric>

#include "list_node.hpp"
#include "tree_node.hpp"

class SortedListToBST {
    ListNode* cur = nullptr;

public:
    TreeNode* sortedListToBST(ListNode* head) {
        int n = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++n;
        cur = head;
        return build(0, n - 1);
    }

private:
    TreeNode* build(int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = std::midpoint(lo, hi);
        TreeNode* left = build(lo, mid - 1);
        TreeNode* root = new TreeNode(cur->val);
        cur = cur->next;
        root->left = left;
        root->right = build(mid + 1, hi);
        return root;
    }
};
