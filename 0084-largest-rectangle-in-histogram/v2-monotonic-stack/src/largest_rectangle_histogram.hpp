#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class LargestRectangleHistogram {
public:
    int largestRectangleArea(const std::vector<int>& heights) {
        std::stack<int> stack;
        int best = 0, n = std::ssize(heights);
        for (int i = 0; i <= n; ++i) {
            int h = i == n ? 0 : heights[i];
            while (!stack.empty() && heights[stack.top()] > h) {
                int height = heights[stack.top()];
                stack.pop();
                int left = stack.empty() ? -1 : stack.top();
                best = std::max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
};
