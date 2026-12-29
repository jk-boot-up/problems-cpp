#pragma once

#include <iterator>
#include <vector>

class ThreeSumMultiplicity {
public:
    int threeSumMulti(const std::vector<int>& arr, int target) {
        std::vector<long long> pairs(201);
        long long total = 0;
        for (int k = 0; k < std::ssize(arr); ++k) {
            int missing = target - arr[k];
            if (missing >= 0 && missing <= 200) total += pairs[missing];
            for (int i = 0; i < k; ++i) ++pairs[arr[i] + arr[k]];
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
