#pragma once

#include <vector>

class PivotPartition {
public:
    std::vector<int> pivotArray(const std::vector<int>& nums, int pivot) {
        std::vector<int> out(nums.size());
        int next = 0;
        for (int group = -1; group <= 1; ++group)
            for (int x : nums)
                if (((x > pivot) - (x < pivot)) == group) out[next++] = x;
        return out;
    }
};
