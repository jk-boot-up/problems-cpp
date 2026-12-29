#pragma once

#include <vector>

class DesignHashSet {
    std::vector<long long> bits = std::vector<long long>(1'000'001 / 64 + 1);

public:
    void add(int key) { bits[key / 64] |= 1LL << (key % 64); }

    void remove(int key) { bits[key / 64] &= ~(1LL << (key % 64)); }

    bool contains(int key) { return ((bits[key / 64] >> (key % 64)) & 1) == 1; }
};
