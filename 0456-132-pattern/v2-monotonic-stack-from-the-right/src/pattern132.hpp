#pragma once

#include <climits>
#include <iterator>
#include <stack>
#include <vector>

class Pattern132 {
public:
    bool find132pattern(const std::vector<int>& nums) {
        std::stack<int> stack;
        long long third = LLONG_MIN;
        for (int i = std::ssize(nums) - 1; i >= 0; --i) {
            if (nums[i] < third) return true;
            while (!stack.empty() && stack.top() < nums[i]) {
                third = stack.top();
                stack.pop();
            }
            stack.push(nums[i]);
        }
        return false;
    }
};
