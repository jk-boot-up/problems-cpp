#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <vector>

class KSmallestPairs {
public:
    std::vector<std::vector<int>> kSmallestPairs(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        auto heapOrder = [&](const std::vector<int>& a, const std::vector<int>& b) {
            return nums1[a[0]] + nums2[a[1]] > nums1[b[0]] + nums2[b[1]];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        for (int i = 0; i < std::min(k, static_cast<int>(nums1.size())); ++i) heap.push({i, 0});
        std::vector<std::vector<int>> out;
        while (std::ssize(out) < k && !heap.empty()) {
            std::vector<int> p = heap.top();
            heap.pop();
            out.push_back({nums1[p[0]], nums2[p[1]]});
            if (p[1] + 1 < std::ssize(nums2)) heap.push({p[0], p[1] + 1});
        }
        return out;
    }
};
