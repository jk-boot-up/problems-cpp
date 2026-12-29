#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ReplaceWithGreatestOnRight {
public:
    std::vector<int> replaceElements(std::vector<int> arr) {
        for (int i = 0; i < std::ssize(arr); ++i) {
            int best = -1;
            for (int j = i + 1; j < std::ssize(arr); ++j) best = std::max(best, arr[j]);
            arr[i] = best;
        }
        return arr;
    }
};
