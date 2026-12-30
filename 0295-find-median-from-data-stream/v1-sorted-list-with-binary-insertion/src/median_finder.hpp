#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class MedianFinder {
    std::vector<int> sorted;

public:
    void addNum(int num) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] < num) lo = mid + 1;
            else hi = mid;
        }
        sorted.insert(sorted.begin() + lo, num);
    }

    double findMedian() {
        int n = std::ssize(sorted);
        return n % 2 == 1 ? sorted[n / 2] : (sorted[n / 2 - 1] + static_cast<double>(sorted[n / 2])) / 2;
    }
};
