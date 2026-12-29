#pragma once

class MyLinkedList {
    struct Node {
        int val = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
    };

    Node* first = new Node();
    Node* last = new Node();
    int size = 0;

public:
    MyLinkedList() {
        first->next = last;
        last->prev = first;
    }

    int get(int index) { return index < 0 || index >= size ? -1 : node(index)->val; }

    void addAtHead(int val) { addAtIndex(0, val); }

    void addAtTail(int val) { addAtIndex(size, val); }

    void addAtIndex(int index, int val) {
        if (index > size) return;
        Node* after = node(index);
        Node* n = new Node();
        n->val = val;
        n->prev = after->prev;
        n->next = after;
        after->prev->next = n;
        after->prev = n;
        ++size;
    }

    void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node* n = node(index);
        n->prev->next = n->next;
        n->next->prev = n->prev;
        --size;
    }

private:
    Node* node(int index) {
        Node* n;
        if (index < size / 2) {
            n = first->next;
            while (index-- > 0) n = n->next;
        } else {
            n = last;
            while (index++ < size) n = n->prev;
        }
        return n;
    }
};
