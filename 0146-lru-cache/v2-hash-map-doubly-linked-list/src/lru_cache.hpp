#pragma once

#include <iterator>

#include "my_hash_map.hpp"

class LRUCache {
    struct Node {
        int key = 0;
        int value = 0;
        Node* prev = nullptr;
        Node* next = nullptr;
    };

    int capacity;
    MyHashMap<int, Node> nodes;  // owns the nodes; they keep their address for as long as they are in the map
    Node head;                   // sentinels
    Node tail;

public:
    explicit LRUCache(int capacity) : capacity(capacity) {
        head.next = &tail;
        tail.prev = &head;
    }

    // The nodes point to each other, so a copy would point into the original.
    LRUCache(const LRUCache&) = delete;
    LRUCache& operator=(const LRUCache&) = delete;

    int get(int key) {
        Node* n = nodes.find(key);
        if (n == nullptr) return -1;
        unlink(n);
        addFront(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.find(key);
        if (n != nullptr) {
            n->value = value;
            unlink(n);
            addFront(n);
            return;
        }
        n = &nodes[key];
        n->key = key;
        n->value = value;
        addFront(n);
        if (std::ssize(nodes) > capacity) {
            Node* lru = tail.prev;
            unlink(lru);
            const int oldest = lru->key;
            nodes.erase(oldest);  // frees the node
        }
    }

private:
    void unlink(Node* n) {
        n->prev->next = n->next;
        n->next->prev = n->prev;
    }

    void addFront(Node* n) {
        n->next = head.next;
        n->prev = &head;
        head.next->prev = n;
        head.next = n;
    }
};
