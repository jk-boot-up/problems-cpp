#pragma once

#include "list_node.hpp"
#include "my_hash_map.hpp"

class RemoveZeroSumNodes {
public:
    ListNode* removeZeroSumSublists(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        MyHashMap<int, ListNode*> last;
        int sum = 0;
        for (ListNode* n = dummy; n != nullptr; n = n->next) last[sum += n->val] = n;
        sum = 0;
        for (ListNode* n = dummy; n != nullptr; n = n->next) n->next = last.at(sum += n->val)->next;
        return dummy->next;
    }
};
