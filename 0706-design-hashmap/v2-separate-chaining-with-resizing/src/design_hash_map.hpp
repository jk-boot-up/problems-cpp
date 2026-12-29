#pragma once

#include <cstddef>
#include <cstdint>
#include <iterator>
#include <vector>

class DesignHashMap {
    struct Node {
        int key;
        int value;
        Node* next;
    };

    std::vector<Node*> buckets = std::vector<Node*>(16);
    int size = 0;

    static std::size_t index(int key, std::size_t capacity) {
        const auto h = static_cast<std::uint32_t>(key);
        return (h ^ (h >> 16)) & (capacity - 1);
    }

public:
    void put(int key, int value) {
        std::size_t i = index(key, buckets.size());
        for (Node* n = buckets[i]; n != nullptr; n = n->next) {
            if (n->key == key) {
                n->value = value;
                return;
            }
        }
        buckets[i] = new Node{key, value, buckets[i]};
        if (++size > std::ssize(buckets) * 3 / 4) resize();
    }

    int get(int key) {
        for (Node* n = buckets[index(key, buckets.size())]; n != nullptr; n = n->next) {
            if (n->key == key) return n->value;
        }
        return -1;
    }

    void remove(int key) {
        // link is the pointer that leads to the current node: a bucket or some node's next
        for (Node** link = &buckets[index(key, buckets.size())]; *link != nullptr; link = &(*link)->next) {
            if ((*link)->key == key) {
                Node* removed = *link;
                *link = removed->next;
                delete removed;
                --size;
                return;
            }
        }
    }

private:
    void resize() {
        std::vector<Node*> old = buckets;
        buckets.assign(old.size() * 2, nullptr);
        for (Node* head : old) {
            for (Node* n = head; n != nullptr;) {
                Node* next = n->next;
                std::size_t i = index(n->key, buckets.size());
                n->next = buckets[i];
                buckets[i] = n;
                n = next;
            }
        }
    }
};
