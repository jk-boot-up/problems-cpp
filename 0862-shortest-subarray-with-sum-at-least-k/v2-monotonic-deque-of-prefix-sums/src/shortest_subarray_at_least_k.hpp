#pragma once

#include <algorithm>
#include <deque>
#include <iterator>
#include <vector>

class ShortestSubarrayAtLeastK {
public:
    int shortestSubarray(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums), best = n + 1;
        std::vector<long long> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + nums[i];
        std::deque<int> starts;
        for (int j = 0; j <= n; ++j) {
            while (!starts.empty() && prefix[j] - prefix[starts.front()] >= k) {
                best = std::min(best, j - starts.front());
                starts.pop_front();
            }
            while (!starts.empty() && prefix[starts.back()] >= prefix[j]) starts.pop_back();
            starts.push_back(j);
        }
        return best > n ? -1 : best;
    }
};
