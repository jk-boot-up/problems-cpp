#pragma once

#include <cstddef>
#include <cstdint>
#include <iterator>
#include <vector>

class DesignHashSet {
    struct Node {
        int key;
        Node* next;
    };

    std::vector<Node*> buckets = std::vector<Node*>(16);
    int size = 0;

    static std::size_t index(int key, std::size_t capacity) {
        const auto h = static_cast<std::uint32_t>(key);
        return (h ^ (h >> 16)) & (capacity - 1);
    }

public:
    void add(int key) {
        if (contains(key)) return;
        std::size_t i = index(key, buckets.size());
        buckets[i] = new Node{key, buckets[i]};
        if (++size > std::ssize(buckets) * 3 / 4) resize();
    }

    bool contains(int key) {
        for (Node* n = buckets[index(key, buckets.size())]; n != nullptr; n = n->next) {
            if (n->key == key) return true;
        }
        return false;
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
