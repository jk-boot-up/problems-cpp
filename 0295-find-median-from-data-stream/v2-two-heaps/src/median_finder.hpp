#pragma once

#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class MedianFinder {
    std::priority_queue<int> low;
    std::priority_queue<int, std::vector<int>, std::greater<>> high;

public:
    void addNum(int num) {
        low.push(num);
        high.push(low.top());
        low.pop();
        if (std::ssize(high) > std::ssize(low)) {
            low.push(high.top());
            high.pop();
        }
    }

    double findMedian() {
        return std::ssize(low) > std::ssize(high) ? low.top() : (low.top() + static_cast<double>(high.top())) / 2;
    }
};
