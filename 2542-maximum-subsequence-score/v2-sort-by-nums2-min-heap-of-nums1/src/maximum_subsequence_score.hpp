#pragma once

#include <algorithm>
#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class MaximumSubsequenceScore {
public:
    long long maxScore(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        int n = std::ssize(nums1);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums2[b] < nums2[a]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> heap;
        long long sum = 0, best = 0;
        for (int i : order) {
            heap.push(nums1[i]);
            sum += nums1[i];
            if (std::ssize(heap) > k) {
                sum -= heap.top();
                heap.pop();
            }
            if (std::ssize(heap) == k) best = std::max(best, sum * nums2[i]);
        }
        return best;
    }
};
