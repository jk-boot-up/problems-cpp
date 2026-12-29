#pragma once

#include "list_node.hpp"

class ReverseEvenLengthGroups {
public:
    ListNode* reverseEvenLengthGroups(ListNode* head) {
        ListNode* end = head;  // last node of the finished part
        for (int size = 2; end->next != nullptr; ++size) {
            int count = 0;
            ListNode* last = end;
            while (count < size && last->next != nullptr) {
                last = last->next;
                ++count;
            }
            if (count % 2 == 0) {
                ListNode* first = end->next;
                for (int k = 1; k < count; ++k) {
                    // move the node after first to the front
                    ListNode* moved = first->next;
                    first->next = moved->next;
                    moved->next = end->next;
                    end->next = moved;
                }
                last = first;
            }
            end = last;
        }
        return head;
    }
};
