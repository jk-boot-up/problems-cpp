#pragma once

#include <iterator>
#include <vector>

#include "list_node.hpp"

class MergeKSortedLists {
public:
    ListNode* mergeKLists(const std::vector<ListNode*>& lists) {
        if (std::ssize(lists) == 0) return nullptr;
        std::vector<ListNode*> a = lists;
        for (int step = 1; step < std::ssize(a); step *= 2) {
            for (int i = 0; i + step < std::ssize(a); i += 2 * step) {
                a[i] = merge(a[i], a[i + step]);
            }
        }
        return a[0];
    }

private:
    static ListNode* merge(ListNode* x, ListNode* y) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (x != nullptr && y != nullptr) {
            if (x->val <= y->val) {
                tail->next = x;
                x = x->next;
            } else {
                tail->next = y;
                y = y->next;
            }
            tail = tail->next;
        }
        tail->next = x != nullptr ? x : y;
        return dummy->next;
    }
};
