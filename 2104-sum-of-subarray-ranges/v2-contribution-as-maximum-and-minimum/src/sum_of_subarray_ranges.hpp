#pragma once

#include <iterator>
#include <stack>
#include <vector>

class SumOfSubarrayRanges {
public:
    long long subArrayRanges(const std::vector<int>& nums) { return sumOfMaxima(nums, 1) + sumOfMaxima(nums, -1); }

private:
    long long sumOfMaxima(const std::vector<int>& nums, int sign) {
        long long sum = 0;
        std::stack<int> stack;
        for (int r = 0; r <= std::ssize(nums); ++r) {
            while (!stack.empty() && (r == std::ssize(nums) || static_cast<long long>(sign) * nums[r] >
                                                                   static_cast<long long>(sign) * nums[stack.top()])) {
                int i = stack.top();
                stack.pop();
                int l = stack.empty() ? -1 : stack.top();
                sum += static_cast<long long>(sign) * nums[i] * (i - l) * (r - i);
            }
            stack.push(r);
        }
        return sum;
    }
};
