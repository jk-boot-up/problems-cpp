#pragma once

#include <memory>
#include <utility>

class MyLinkedList {
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node first;  // sentinels before the first and after the last element
    Node* last;
    int size = 0;

public:
    MyLinkedList() {
        first.next = std::make_unique<Node>();
        last = first.next.get();
        last->prev = &first;
    }

    // The nodes point back to the sentinel inside this object, so it must stay where it is.
    MyLinkedList(const MyLinkedList&) = delete;
    MyLinkedList& operator=(const MyLinkedList&) = delete;

    int get(int index) { return index < 0 || index >= size ? -1 : node(index)->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* after = node(index);
        Node* before = after->prev;
        auto n = std::make_unique<Node>();
        n->val = val;
        n->prev = before;
        after->prev = n.get();
        n->next = std::move(before->next);
        before->next = std::move(n);
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* n = node(index);
        n->next->prev = n->prev;
        n->prev->next = std::move(n->next);  // frees n
        --size;
    }

private:
    Node* node(int index) {
        Node* n;
        if (index < size / 2) {
            n = first.next.get();
            while (index-- > 0) n = n->next.get();
        } else {
            n = last;
            while (index++ < size) n = n->prev;
        }
        return n;
    }
};
