#pragma once

#include <cstddef>
#include <cstdint>
#include <iterator>
#include <memory>
#include <utility>
#include <vector>

class DesignHashMap {
    struct Node {
        int key;
        int value;
        std::unique_ptr<Node> next;  // every node owns the next one in its bucket
    };

    std::vector<std::unique_ptr<Node>> buckets{16};
    int size = 0;

    static std::size_t index(int key, std::size_t capacity) {
        const auto h = static_cast<std::uint32_t>(key);
        return (h ^ (h >> 16)) & (capacity - 1);
    }

public:
    void put(int key, int value) {
        std::size_t i = index(key, buckets.size());
        for (Node* n = buckets[i].get(); n != nullptr; n = n->next.get()) {
            if (n->key == key) {
                n->value = value;
                return;
            }
        }
        buckets[i].reset(new Node{key, value, std::move(buckets[i])});
        if (++size > std::ssize(buckets) * 3 / 4) resize();
    }

    int get(int key) {
        for (Node* n = buckets[index(key, buckets.size())].get(); n != nullptr; n = n->next.get()) {
            if (n->key == key) return n->value;
        }
        return -1;
    }

    void remove(int key) {
        // link is the pointer that leads to the current node: a bucket or some node's next
        for (std::unique_ptr<Node>* link = &buckets[index(key, buckets.size())]; *link != nullptr; link = &(*link)->next) {
            if ((*link)->key == key) {
                *link = std::move((*link)->next);  // frees the removed node
                --size;
                return;
            }
        }
    }

private:
    void resize() {
        std::vector<std::unique_ptr<Node>> old(buckets.size() * 2);
        std::swap(old, buckets);
        for (std::unique_ptr<Node>& head : old) {
            while (head != nullptr) {
                std::unique_ptr<Node> n = std::move(head);
                head = std::move(n->next);
                std::unique_ptr<Node>& bucket = buckets[index(n->key, buckets.size())];
                n->next = std::move(bucket);
                bucket = std::move(n);
            }
        }
    }
};
