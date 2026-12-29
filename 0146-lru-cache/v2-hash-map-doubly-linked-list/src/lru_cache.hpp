#pragma once

#include <iterator>

#include "my_hash_map.hpp"

class LRUCache {
    struct Node {
        int key = 0;
        int value = 0;
        Node* prev = nullptr;
        Node* next = nullptr;

        Node(int key, int value) : key(key), value(value) {}
    };

    int capacity = 0;
    MyHashMap<int, Node*> nodes;
    Node* head = new Node(0, 0);  // sentinels
    Node* tail = new Node(0, 0);

public:
    explicit LRUCache(int capacity) : capacity(capacity) {
        head->next = tail;
        tail->prev = head;
    }

    int get(int key) {
        Node* n = nodes.getOrDefault(key, nullptr);
        if (n == nullptr) return -1;
        unlink(n);
        addFront(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.getOrDefault(key, nullptr);
        if (n != nullptr) {
            n->value = value;
            unlink(n);
            addFront(n);
            return;
        }
        n = new Node(key, value);
        nodes[key] = n;
        addFront(n);
        if (std::ssize(nodes) > capacity) {
            Node* lru = tail->prev;
            unlink(lru);
            nodes.erase(lru->key);
        }
    }

private:
    void unlink(Node* n) {
        n->prev->next = n->next;
        n->next->prev = n->prev;
    }

    void addFront(Node* n) {
        n->next = head->next;
        n->prev = head;
        head->next->prev = n;
        head->next = n;
    }
};
