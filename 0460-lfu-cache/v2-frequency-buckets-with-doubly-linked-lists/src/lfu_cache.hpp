#pragma once

#include <iterator>
#include <memory>

#include "my_hash_map.hpp"

class LFUCache {
    struct Node {
        int key = 0;
        int value = 0;
        int freq = 1;
        Node* prev = nullptr;
        Node* next = nullptr;
    };

    /** A doubly linked list between two sentinels; the most recently used node is first. */
    struct Bucket {
        Node head;
        Node tail;
        int size = 0;

        Bucket() {
            head.next = &tail;
            tail.prev = &head;
        }

        void addFirst(Node* n) {
            n->next = head.next;
            n->prev = &head;
            head.next->prev = n;
            head.next = n;
            ++size;
        }

        void remove(Node* n) {
            n->prev->next = n->next;
            n->next->prev = n->prev;
            --size;
        }
    };

    int capacity;
    MyHashMap<int, Node> nodes;                       // owns the nodes; they keep their address while in the map
    MyHashMap<int, std::unique_ptr<Bucket>> buckets;  // frequency -> its nodes
    int minFreq = 0;

public:
    explicit LFUCache(int capacity) : capacity(capacity) {}

    // The nodes point to each other, so a copy would point into the original.
    LFUCache(const LFUCache&) = delete;
    LFUCache& operator=(const LFUCache&) = delete;

    int get(int key) {
        Node* n = nodes.find(key);
        if (n == nullptr) return -1;
        touch(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.find(key);
        if (n != nullptr) {
            n->value = value;
            touch(n);
            return;
        }
        if (std::ssize(nodes) == capacity) {
            Bucket& b = bucket(minFreq);
            Node* victim = b.tail.prev;
            b.remove(victim);
            const int evicted = victim->key;
            nodes.erase(evicted);  // frees the node
        }
        n = &nodes[key];
        n->key = key;
        n->value = value;
        bucket(1).addFirst(n);
        minFreq = 1;
    }

private:
    void touch(Node* n) {
        Bucket& b = bucket(n->freq);
        b.remove(n);
        if (b.size == 0 && minFreq == n->freq) ++minFreq;
        ++n->freq;
        bucket(n->freq).addFirst(n);
    }

    /** The bucket of this frequency, created on first use. */
    Bucket& bucket(int freq) {
        std::unique_ptr<Bucket>& b = buckets[freq];
        if (b == nullptr) b = std::make_unique<Bucket>();
        return *b;
    }
};
