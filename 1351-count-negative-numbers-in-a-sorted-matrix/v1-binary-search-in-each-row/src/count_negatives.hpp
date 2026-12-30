#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class CountNegatives {
public:
    int countNegatives(const std::vector<std::vector<int>>& grid) {
        int count = 0;
        for (const std::vector<int>& row : grid) {
            int low = 0, high = std::ssize(row);
            while (low < high) {
                int mid = std::midpoint(low, high);
                if (row[mid] < 0) high = mid;
                else low = mid + 1;
            }
            count += std::ssize(row) - low;
        }
        return count;
    }
};
