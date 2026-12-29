#pragma once

#include <iterator>
#include <utility>
#include <vector>

class DistributeElements {
public:
    std::vector<int> resultArray(const std::vector<int>& nums) {
        int n = std::ssize(nums), left = 0, right = n - 1;
        std::vector<int> out(n);
        out[left] = nums[0];
        out[right] = nums[1];
        for (int i = 2; i < n; ++i) {
            if (out[left] > out[right]) out[++left] = nums[i];
            else out[--right] = nums[i];
        }
        for (int i = right, j = n - 1; i < j; ++i, --j) {
            std::swap(out[i], out[j]);
        }
        return out;
    }
};
