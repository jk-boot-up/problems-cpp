#pragma once

#include <iterator>

#include "my_hash_map.hpp"

class LFUCache {
    struct Node {
        int key;
        int value;
        int freq = 1;
        Node* prev = nullptr;
        Node* next = nullptr;

        Node(int key, int value) : key(key), value(value) {}
    };

    /** A doubly linked list between two sentinels; the most recently used node is first. */
    struct Bucket {
        Node* head = new Node(0, 0);
        Node* tail = new Node(0, 0);
        int size = 0;

        Bucket() {
            head->next = tail;
            tail->prev = head;
        }

        void addFirst(Node* n) {
            n->next = head->next;
            n->prev = head;
            head->next->prev = n;
            head->next = n;
            ++size;
        }

        void remove(Node* n) {
            n->prev->next = n->next;
            n->next->prev = n->prev;
            --size;
        }
    };

    int capacity;
    MyHashMap<int, Node*> nodes;
    MyHashMap<int, Bucket*> buckets;
    int minFreq = 0;

public:
    explicit LFUCache(int capacity) : capacity(capacity) {}

    int get(int key) {
        Node* n = nodes.getOrDefault(key, nullptr);
        if (n == nullptr) return -1;
        touch(n);
        return n->value;
    }

    void put(int key, int value) {
        Node* n = nodes.getOrDefault(key, nullptr);
        if (n != nullptr) {
            n->value = value;
            touch(n);
            return;
        }
        if (std::ssize(nodes) == capacity) {
            Bucket* b = buckets.at(minFreq);
            Node* victim = b->tail->prev;
            b->remove(victim);
            nodes.erase(victim->key);
            delete victim;
        }
        n = new Node(key, value);
        nodes[key] = n;
        bucket(1)->addFirst(n);
        minFreq = 1;
    }

private:
    void touch(Node* n) {
        Bucket* b = buckets.at(n->freq);
        b->remove(n);
        if (b->size == 0 && minFreq == n->freq) ++minFreq;
        ++n->freq;
        bucket(n->freq)->addFirst(n);
    }

    /** The bucket of this frequency, created on first use. */
    Bucket* bucket(int freq) {
        Bucket*& b = buckets[freq];
        if (b == nullptr) b = new Bucket();
        return b;
    }
};
