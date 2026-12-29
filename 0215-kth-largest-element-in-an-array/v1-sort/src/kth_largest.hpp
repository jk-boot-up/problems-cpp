#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class KthLargest {
public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        return a[std::ssize(a) - k];
    }
};
