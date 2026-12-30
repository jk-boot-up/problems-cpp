#pragma once

#include <cstddef>
#include <initializer_list>
#include <memory>
#include <vector>

/** Singly linked list node used by the LeetCode list problems. */
struct ListNode {
    int val;
    ListNode* next;

    explicit ListNode(int v, ListNode* n = nullptr) : val(v), next(n) {}

    // On LeetCode, nobody frees the nodes. Here every node is remembered and freed when the program ends, so the
    // solutions can follow LeetCode's rules, and a leak check reports only real mistakes.
    static void* operator new(std::size_t size) {
        static std::vector<std::unique_ptr<std::byte[]>> nodes;
        return nodes.emplace_back(std::make_unique<std::byte[]>(size)).get();
    }
    static void operator delete(void*) noexcept {}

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
