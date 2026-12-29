#pragma once

class Skiplist {
    struct Node {
        int val = 0;
        Node* next = nullptr;

        Node(int val, Node* next) : val(val), next(next) {}
    };

    Node* head = new Node(-1, nullptr);

public:
    Skiplist() {}

private:
    Node* before(int num) {
        Node* at = head;
        while (at->next != nullptr && at->next->val < num) at = at->next;
        return at;
    }

public:
    bool search(int target) {
        Node* p = before(target);
        return p->next != nullptr && p->next->val == target;
    }

    void add(int num) {
        Node* p = before(num);
        p->next = new Node(num, p->next);
    }

    bool erase(int num) {
        Node* p = before(num);
        if (p->next == nullptr || p->next->val != num) return false;
        p->next = p->next->next;
        return true;
    }
};
