#pragma once

#include <climits>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class AllOne {
    /** A set that can hand out any one element in O(1): a list plus the position of each element. */
    struct KeySet {
        std::vector<std::string> items;
        MyHashMap<std::string, int> at;

        void add(const std::string& s) {
            at[s] = std::ssize(items);
            items.push_back(s);
        }

        void remove(const std::string& s) {
            int i = at.at(s);
            const std::string last = items.back();
            items[i] = last;
            at[last] = i;
            items.pop_back();
            at.erase(s);
        }
    };

    struct Bucket {
        int count;
        KeySet keys;
        Bucket* prev = nullptr;
        Bucket* next = nullptr;

        explicit Bucket(int count) : count(count) {}
    };

    Bucket* head = new Bucket(0);
    Bucket* tail = new Bucket(INT_MAX);
    MyHashMap<std::string, Bucket*> where;

public:
    AllOne() {
        head->next = tail;
        tail->prev = head;
    }

    void inc(const std::string& key) {
        Bucket* b = where.getOrDefault(key, head);
        move(key, b, b->next->count == b->count + 1 ? b->next : insertAfter(b, b->count + 1));
    }

    void dec(const std::string& key) {
        Bucket* b = where.at(key);
        if (b->count == 1) move(key, b, nullptr);
        else move(key, b, b->prev->count == b->count - 1 ? b->prev : insertAfter(b->prev, b->count - 1));
    }

    std::string getMaxKey() { return tail->prev == head ? "" : tail->prev->keys.items.front(); }

    std::string getMinKey() { return head->next == tail ? "" : head->next->keys.items.front(); }

private:
    void move(const std::string& key, Bucket* from, Bucket* to) {
        if (to == nullptr) {
            where.erase(key);
        } else {
            to->keys.add(key);
            where[key] = to;
        }
        if (from == head) return;
        from->keys.remove(key);
        if (from->keys.items.empty()) {
            from->prev->next = from->next;
            from->next->prev = from->prev;
            delete from;
        }
    }

    Bucket* insertAfter(Bucket* left, int count) {
        auto* b = new Bucket(count);
        b->prev = left;
        b->next = left->next;
        left->next->prev = b;
        left->next = b;
        return b;
    }
};
