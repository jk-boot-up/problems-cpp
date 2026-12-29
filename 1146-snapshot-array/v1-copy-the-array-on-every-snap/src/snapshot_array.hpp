#pragma once

#include <iterator>
#include <vector>

class SnapshotArray {
    std::vector<int> current;
    std::vector<std::vector<int>> copies;

public:
    explicit SnapshotArray(int length) { current = std::vector<int>(length); }

    void set(int index, int val) { current[index] = val; }

    int snap() {
        copies.push_back(current);
        return std::ssize(copies) - 1;
    }

    int get(int index, int snap_id) { return copies[snap_id][index]; }
};
