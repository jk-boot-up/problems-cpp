#pragma once

#include <iterator>
#include <random>
#include <vector>

class Skiplist {
    static constexpr int LEVELS = 16;

    struct Node {
        int val;
        std::vector<Node*> next;

        Node(int val, int height) : val(val), next(height) {}
    };

    Node head{-1, LEVELS};
    std::mt19937 random{std::random_device{}()};

public:
    Skiplist() = default;

    // Level 0 links every node, so walking it reaches all of them.
    ~Skiplist() {
        for (Node* n = head.next[0]; n != nullptr;) {
            Node* next = n->next[0];
            delete n;
            n = next;
        }
    }

    Skiplist(const Skiplist&) = delete;
    Skiplist& operator=(const Skiplist&) = delete;

    bool search(int target) {
        Node* n = before(target)[0]->next[0];
        return n != nullptr && n->val == target;
    }

    void add(int num) {
        std::vector<Node*> path = before(num);
        int height = 1;
        while (height < LEVELS && std::bernoulli_distribution(0.5)(random)) ++height;
        Node* n = new Node(num, height);
        for (int l = 0; l < height; ++l) {
            n->next[l] = path[l]->next[l];
            path[l]->next[l] = n;
        }
    }

    bool erase(int num) {
        std::vector<Node*> path = before(num);
        Node* n = path[0]->next[0];
        if (n == nullptr || n->val != num) return false;
        for (int l = 0; l < std::ssize(n->next); ++l) path[l]->next[l] = n->next[l];
        delete n;
        return true;
    }

private:
    /** On every level, the last node with a value smaller than num. */
    std::vector<Node*> before(int num) {
        std::vector<Node*> path(LEVELS);
        Node* at = &head;
        for (int l = LEVELS - 1; l >= 0; --l) {
            while (at->next[l] != nullptr && at->next[l]->val < num) at = at->next[l];
            path[l] = at;
        }
        return path;
    }
};
