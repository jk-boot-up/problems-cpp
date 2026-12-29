#pragma once

#include <iterator>
#include <vector>

class DesignHashSet {
    std::vector<int> keys;

public:
    void add(int key) {
        if (find(key) < 0) keys.push_back(key);
    }

    void remove(int key) {
        int i = find(key);
        if (i < 0) return;
        keys[i] = keys.back();
        keys.pop_back();
    }

    bool contains(int key) { return find(key) >= 0; }

private:
    int find(int key) {
        int i = std::ssize(keys) - 1;
        while (i >= 0 && keys[i] != key) --i;
        return i;
    }
};
