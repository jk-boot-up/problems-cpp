#pragma once

#include <initializer_list>
#include <vector>

/** Singly linked list node used by the LeetCode list problems. As on LeetCode, nodes are plain and are not freed. */
struct ListNode {
    int val;
    ListNode* next;

    explicit ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}

    /** Builds a list from the given values and returns its head (nullptr when empty). */
    static ListNode* of(const std::vector<int>& values) {
        ListNode* head = nullptr;
        ListNode** tail = &head;
        for (int v : values) {
            *tail = new ListNode(v);
            tail = &(*tail)->next;
        }
        return head;
    }

    /** Copies the values of the list that starts at head. */
    static std::vector<int> toArray(const ListNode* head) {
        std::vector<int> out;
        for (const ListNode* n = head; n != nullptr; n = n->next) out.push_back(n->val);
        return out;
    }
};
