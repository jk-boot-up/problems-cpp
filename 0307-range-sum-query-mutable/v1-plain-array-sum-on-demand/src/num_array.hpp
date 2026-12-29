#pragma once

#include <vector>

class NumArray {
    std::vector<int> values;

public:
    explicit NumArray(const std::vector<int>& nums) { values = nums; }

    void update(int index, int val) { values[index] = val; }

    int sumRange(int left, int right) {
        int s = 0;
        for (int i = left; i <= right; ++i) s += values[i];
        return s;
    }
};
