#pragma once

#include <algorithm>
#include <climits>
#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class MinimumDifferenceAfterRemoval {
public:
    long long minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 3;
        std::vector<long long> left(n + 1);  // left[i]: sum of the smallest n of the first n + i numbers
        std::priority_queue<int> smallest;   // the n smallest so far, largest on top
        long long sum = 0;
        for (int i = 0; i < 2 * n; ++i) {
            smallest.push(nums[i]);
            sum += nums[i];
            if (i >= n) {
                sum -= smallest.top();
                smallest.pop();
            }
            if (i >= n - 1) left[i - n + 1] = sum;
        }
        std::priority_queue<int, std::vector<int>, std::greater<>> largest;  // the n largest so far, smallest on top
        sum = 0;
        long long best = LLONG_MAX;
        for (int i = 3 * n - 1; i >= n; --i) {
            largest.push(nums[i]);
            sum += nums[i];
            if (i < 2 * n) {
                sum -= largest.top();
                largest.pop();
            }
            if (i <= 2 * n) best = std::min(best, left[i - n] - sum);
        }
        return best;
    }
};
