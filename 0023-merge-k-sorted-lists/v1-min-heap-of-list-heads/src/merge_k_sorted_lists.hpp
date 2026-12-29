#pragma once

#include <queue>
#include <vector>

#include "list_node.hpp"

class MergeKSortedLists {
public:
    ListNode* mergeKLists(const std::vector<ListNode*>& lists) {
        auto heapOrder = [](ListNode* a, ListNode* b) { return a->val > b->val; };
        std::priority_queue<ListNode*, std::vector<ListNode*>, decltype(heapOrder)> heap(heapOrder);
        for (ListNode* l : lists)
            if (l != nullptr) heap.push(l);
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        while (!heap.empty()) {
            ListNode* n = heap.top();
            heap.pop();
            tail->next = n;
            tail = n;
            if (n->next != nullptr) heap.push(n->next);
        }
        return dummy->next;
    }
};
