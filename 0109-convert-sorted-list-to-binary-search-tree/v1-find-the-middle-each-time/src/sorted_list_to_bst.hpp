#pragma once

#include "list_node.hpp"
#include "tree_node.hpp"

class SortedListToBST {
public:
    TreeNode* sortedListToBST(ListNode* head) { return build(head, nullptr); }

private:
    TreeNode* build(ListNode* from, ListNode* end) {
        if (from == end) return nullptr;
        ListNode* slow = from;
        ListNode* fast = from;
        while (fast != end && fast->next != end) {
            slow = slow->next;
            fast = fast->next->next;
        }
        TreeNode* root = new TreeNode(slow->val);
        root->left = build(from, slow);
        root->right = build(slow->next, end);
        return root;
    }
};
