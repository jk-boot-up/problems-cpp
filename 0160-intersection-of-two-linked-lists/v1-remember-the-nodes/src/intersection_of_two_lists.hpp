#pragma once

#include "list_node.hpp"
#include "my_hash_set.hpp"

class IntersectionOfTwoLists {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        MyHashSet<ListNode*> seen;
        for (ListNode* node = headA; node != nullptr; node = node->next) seen.insert(node);
        for (ListNode* node = headB; node != nullptr; node = node->next)
            if (seen.contains(node)) return node;
        return nullptr;
    }
};
