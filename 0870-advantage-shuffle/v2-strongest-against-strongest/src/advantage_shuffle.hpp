#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AdvantageShuffle {
public:
    std::vector<int> advantageCount(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int n = std::ssize(nums1), small = 0, large = n - 1;
        std::vector<int> own = nums1;
        std::vector<int> out(n);
        std::sort(own.begin(), own.end());
        std::vector<int> order(n);
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums2[a] < nums2[b]; });
        for (int k = n - 1; k >= 0; --k) {
            int i = order[k];
            out[i] = own[large] > nums2[i] ? own[large--] : own[small++];
        }
        return out;
    }
};
