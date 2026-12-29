#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class ConsecutiveOnes {
public:
    int minMoves(const std::vector<int>& nums, int k) {
        std::vector<int> q;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] == 1) q.push_back(i - static_cast<int>(q.size()));
        std::vector<long long> sum(q.size() + 1);
        for (int i = 0; i < std::ssize(q); ++i) sum[i + 1] = sum[i] + q[i];
        int left = k / 2, right = k - 1 - left;
        long long best = LLONG_MAX;
        for (int i = 0; i + k <= std::ssize(q); ++i) {
            int mid = i + left;
            long long cost =
                (sum[i + k] - sum[mid + 1]) - (sum[mid] - sum[i]) + static_cast<long long>(left - right) * q[mid];
            best = std::min(best, cost);
        }
        return static_cast<int>(best);
    }
};
