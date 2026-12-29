#pragma once

#include "list_node.hpp"
#include "my_hash_set.hpp"

class LinkedListCycle {
public:
    bool hasCycle(ListNode* head) {
        MyHashSet<ListNode*> seen;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (!seen.insert(n)) return true;
        }
        return false;
    }
};
