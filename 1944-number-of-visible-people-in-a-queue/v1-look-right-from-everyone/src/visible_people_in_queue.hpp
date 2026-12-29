#pragma once

#include <iterator>
#include <vector>

class VisiblePeopleInQueue {
public:
    std::vector<int> canSeePersonsCount(const std::vector<int>& heights) {
        int n = std::ssize(heights);
        std::vector<int> seen(n);
        for (int i = 0; i < n; ++i) {
            int tallest = 0;
            for (int j = i + 1; j < n && tallest < heights[i]; ++j) {
                if (heights[j] > tallest) {
                    ++seen[i];
                    tallest = heights[j];
                }
            }
        }
        return seen;
    }
};
