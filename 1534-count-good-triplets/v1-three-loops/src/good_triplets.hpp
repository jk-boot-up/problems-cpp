#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class GoodTriplets {
public:
    int countGoodTriplets(const std::vector<int>& arr, int a, int b, int c) {
        int total = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                if (std::abs(arr[i] - arr[j]) > a) continue;
                for (int k = j + 1; k < std::ssize(arr); ++k)
                    if (std::abs(arr[j] - arr[k]) <= b && std::abs(arr[i] - arr[k]) <= c) ++total;
            }
        }
        return total;
    }
};
