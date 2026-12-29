#pragma once

#include <iterator>
#include <vector>

class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        int count = 0;
        for (int i = 0; i + k <= std::ssize(arr); ++i) {
            int sum = 0;
            for (int j = i; j < i + k; ++j) sum += arr[j];
            if (sum >= k * threshold) ++count;
        }
        return count;
    }
};
