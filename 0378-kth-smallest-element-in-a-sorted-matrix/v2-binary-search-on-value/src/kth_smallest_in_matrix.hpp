#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class KthSmallestInMatrix {
public:
    int kthSmallest(const std::vector<std::vector<int>>& matrix, int k) {
        int n = std::ssize(matrix);
        long long lo = matrix[0][0], hi = matrix[n - 1][n - 1];
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi);  // rounds down, also for negative values
            if (countAtMost(matrix, mid) < k) lo = mid + 1;
            else hi = mid;
        }
        return static_cast<int>(lo);
    }

private:
    int countAtMost(const std::vector<std::vector<int>>& m, long long x) {
        int n = std::ssize(m), row = n - 1, col = 0, count = 0;
        while (row >= 0 && col < n) {
            if (m[row][col] <= x) {
                count += row + 1;
                ++col;
            } else {
                --row;
            }
        }
        return count;
    }
};
