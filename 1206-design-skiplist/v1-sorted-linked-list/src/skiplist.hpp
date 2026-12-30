#pragma once

#include <memory>
#include <utility>

class Skiplist {
    struct Node {
        int val = -1;
        std::unique_ptr<Node> next;  // every node owns the next one
    };

    Node head;

public:
    Skiplist() = default;

    /** Frees the nodes one by one; the default would recurse once per node, too deep for a long list. */
    ~Skiplist() {
        while (head.next != nullptr) head.next = std::move(head.next->next);
    }

    bool search(int target) {
        Node* p = before(target);
        return p->next != nullptr && p->next->val == target;
    }

    void add(int num) {
        Node* p = before(num);
        auto node = std::make_unique<Node>();
        node->val = num;
        node->next = std::move(p->next);
        p->next = std::move(node);
    }

    bool erase(int num) {
        Node* p = before(num);
        if (p->next == nullptr || p->next->val != num) return false;
        p->next = std::move(p->next->next);  // frees the node in between
        return true;
    }

private:
    /** The last node with a value smaller than num. */
    Node* before(int num) {
        Node* at = &head;
        while (at->next != nullptr && at->next->val < num) at = at->next.get();
        return at;
    }
};
