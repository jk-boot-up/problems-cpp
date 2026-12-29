#pragma once

#include <iterator>
#include <vector>

class VisiblePeopleInQueue {
public:
    std::vector<int> canSeePersonsCount(const std::vector<int>& heights) {
        int n = std::ssize(heights), top = -1;
        std::vector<int> seen(n);
        std::vector<int> stack(n);
        for (int i = n - 1; i >= 0; --i) {
            while (top >= 0 && stack[top] < heights[i]) {
                --top;
                ++seen[i];
            }
            if (top >= 0) ++seen[i];
            stack[++top] = heights[i];
        }
        return seen;
    }
};
