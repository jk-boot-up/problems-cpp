#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LargestRectangleHistogram {
public:
    int largestRectangleArea(const std::vector<int>& heights) {
        int best = 0;
        for (int left = 0; left < std::ssize(heights); ++left) {
            int lowest = heights[left];
            for (int right = left; right < std::ssize(heights); ++right) {
                lowest = std::min(lowest, heights[right]);
                best = std::max(best, lowest * (right - left + 1));
            }
        }
        return best;
    }
};
