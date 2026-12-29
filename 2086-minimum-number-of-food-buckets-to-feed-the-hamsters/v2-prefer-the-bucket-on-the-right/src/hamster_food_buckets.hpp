#pragma once

#include <iterator>
#include <string>

class HamsterFoodBuckets {
public:
    int minimumBuckets(const std::string& hamsters) {
        int buckets = 0, n = std::ssize(hamsters);
        for (int i = 0; i < n; ++i) {
            if (hamsters[i] == '.') continue;
            if (i + 1 < n && hamsters[i + 1] == '.') i += 2;  // also feeds a hamster at i + 2
            else if (i == 0 || hamsters[i - 1] == 'H') return -1;
            ++buckets;
        }
        return buckets;
    }
};
