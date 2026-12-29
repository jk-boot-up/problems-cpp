#pragma once

#include "list_node.hpp"
#include "my_hash_set.hpp"

class LinkedListCycleII {
public:
    ListNode* detectCycle(ListNode* head) {
        MyHashSet<ListNode*> seen;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (!seen.insert(n)) return n;
        }
        return nullptr;
    }
};
