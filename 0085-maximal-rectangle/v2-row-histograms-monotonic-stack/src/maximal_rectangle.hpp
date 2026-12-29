#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <string>
#include <vector>

class MaximalRectangle {
public:
    int maximalRectangle(const std::vector<std::string>& matrix) {
        int n = std::ssize(matrix[0]), best = 0;
        std::vector<int> heights(n);
        for (const std::string& row : matrix) {
            for (int c = 0; c < n; ++c) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            best = std::max(best, largest(heights));
        }
        return best;
    }

private:
    static int largest(const std::vector<int>& h) {
        std::stack<int> stack;
        int best = 0;
        for (int i = 0; i <= std::ssize(h); ++i) {
            int cur = i == std::ssize(h) ? 0 : h[i];
            while (!stack.empty() && h[stack.top()] > cur) {
                int height = h[stack.top()];
                stack.pop();
                int left = stack.empty() ? -1 : stack.top();
                best = std::max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
};
