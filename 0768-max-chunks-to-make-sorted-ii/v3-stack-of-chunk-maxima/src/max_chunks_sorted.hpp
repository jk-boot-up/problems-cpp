#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class MaxChunksSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::stack<int> maxima;
        for (int x : arr) {
            int max = maxima.empty() ? x : std::max(x, maxima.top());
            while (!maxima.empty() && maxima.top() > x) maxima.pop();
            maxima.push(max);
        }
        return std::ssize(maxima);
    }
};
