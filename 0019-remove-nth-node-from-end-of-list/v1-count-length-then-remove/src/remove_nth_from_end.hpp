#pragma once

#include "list_node.hpp"

class RemoveNthFromEnd {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int length = 0;
        for (ListNode* p = head; p != nullptr; p = p->next) ++length;
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        for (int i = 0; i < length - n; ++i) prev = prev->next;
        prev->next = prev->next->next;
        return dummy->next;
    }
};
