#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class UniqueOccurrences {
public:
    bool uniqueOccurrences(std::vector<int> arr) {
        std::sort(arr.begin(), arr.end());
        std::vector<int> counts(arr.size());
        int groups = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            if (i > 0 && arr[i] != arr[i - 1]) ++groups;
            ++counts[groups];
        }
        std::sort(counts.begin(), counts.begin() + groups + 1);
        for (int i = 1; i <= groups; ++i)
            if (counts[i] == counts[i - 1]) return false;
        return true;
    }
};
