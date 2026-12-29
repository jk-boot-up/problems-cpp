#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HeightChecker {
public:
    int heightChecker(const std::vector<int>& heights) {
        std::vector<int> expected = heights;
        std::sort(expected.begin(), expected.end());
        int wrong = 0;
        for (int i = 0; i < std::ssize(heights); ++i)
            if (heights[i] != expected[i]) ++wrong;
        return wrong;
    }
};
