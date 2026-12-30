#pragma once

#include <memory>
#include <utility>

class MyLinkedList {
    struct Node {
        int val = 0;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node start;  // sentinel before the first element
    int size = 0;

public:
    int get(int index) { return index < 0 || index >= size ? -1 : before(index)->next->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* b = before(index);
        auto node = std::make_unique<Node>();
        node->val = val;
        node->next = std::move(b->next);
        b->next = std::move(node);
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* b = before(index);
        b->next = std::move(b->next->next);  // frees the node in between
        --size;
    }

private:
    Node* before(int index) {
        Node* n = &start;
        while (index-- > 0) n = n->next.get();
        return n;
    }
};
