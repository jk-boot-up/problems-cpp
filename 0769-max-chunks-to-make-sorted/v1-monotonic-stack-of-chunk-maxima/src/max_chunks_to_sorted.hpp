#pragma once

#include <algorithm>
#include <iterator>
#include <stack>
#include <vector>

class MaxChunksToSorted {
public:
    int maxChunksToSorted(const std::vector<int>& arr) {
        std::stack<int> maxima;
        for (int x : arr) {
            int max = x;
            while (!maxima.empty() && maxima.top() > x) {
                max = std::max(max, maxima.top());
                maxima.pop();
            }
            maxima.push(max);
        }
        return std::ssize(maxima);
    }
};
