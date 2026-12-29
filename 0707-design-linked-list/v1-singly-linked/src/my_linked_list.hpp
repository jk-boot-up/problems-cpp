#pragma once

class MyLinkedList {
    struct Node {
        int val = 0;
        Node* next = nullptr;

        Node(int val, Node* next) : val(val), next(next) {}
    };

    Node* start = new Node(0, nullptr);
    int size = 0;

public:
    MyLinkedList() {}

    int get(int index) { return index < 0 || index >= size ? -1 : before(index)->next->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* b = before(index);
        b->next = new Node(val, b->next);
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* b = before(index);
        b->next = b->next->next;
        --size;
    }

private:
    Node* before(int index) {
        Node* n = start;
        while (index-- > 0) n = n->next;
        return n;
    }
};
