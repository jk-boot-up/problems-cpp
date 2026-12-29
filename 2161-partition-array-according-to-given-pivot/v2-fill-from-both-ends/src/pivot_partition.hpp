#pragma once

#include <iterator>
#include <vector>

class PivotPartition {
public:
    std::vector<int> pivotArray(const std::vector<int>& nums, int pivot) {
        int n = std::ssize(nums), front = 0, back = n - 1;
        std::vector<int> out(n);
        for (int i = 0, j = n - 1; i < n; ++i, --j) {
            if (nums[i] < pivot) out[front++] = nums[i];
            if (nums[j] > pivot) out[back--] = nums[j];
        }
        while (front <= back) out[front++] = pivot;
        return out;
    }
};
