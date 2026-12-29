#pragma once

#include <algorithm>
#include <vector>

class DesignHashMap {
    std::vector<int> values = std::vector<int>(1'000'001);

public:
    DesignHashMap() { std::fill(values.begin(), values.end(), -1); }

    void put(int key, int value) { values[key] = value; }

    int get(int key) { return values[key]; }

    void remove(int key) { values[key] = -1; }
};
