#pragma once

#include <iterator>
#include <vector>

class SubarraysAboveAverage {
public:
    int numOfSubarrays(const std::vector<int>& arr, int k, int threshold) {
        int sum = -k * threshold, count = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            sum += arr[i];
            if (i >= k) sum -= arr[i - k];
            if (i >= k - 1 && sum >= 0) ++count;
        }
        return count;
    }
};
