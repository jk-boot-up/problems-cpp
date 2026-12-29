#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class DistanceValue {
public:
    int findTheDistanceValue(const std::vector<int>& arr1, const std::vector<int>& arr2, int d) {
        int count = 0;
        for (int x : arr1) {
            int j = 0;
            while (j < std::ssize(arr2) && std::abs(x - arr2[j]) > d) ++j;
            if (j == std::ssize(arr2)) ++count;
        }
        return count;
    }
};
