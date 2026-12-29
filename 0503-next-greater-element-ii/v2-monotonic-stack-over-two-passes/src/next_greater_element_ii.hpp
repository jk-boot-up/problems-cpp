#pragma once

#include <iterator>
#include <stack>
#include <vector>

class NextGreaterElementII {
public:
    std::vector<int> nextGreaterElements(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n, -1);
        std::stack<int> stack;
        for (int i = 0; i < 2 * n; ++i) {
            int x = nums[i % n];
            while (!stack.empty() && nums[stack.top()] < x) {
                out[stack.top()] = x;
                stack.pop();
            }
            if (i < n) stack.push(i);
        }
        return out;
    }
};
