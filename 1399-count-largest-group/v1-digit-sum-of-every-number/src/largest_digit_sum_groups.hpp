#pragma once

#include <algorithm>
#include <string>
#include <vector>

class LargestDigitSumGroups {
public:
    int countLargestGroup(int n) {
        std::vector<int> size(9 * std::to_string(n).size() + 1);
        int max = 0, groups = 0;
        for (int i = 1; i <= n; ++i) {
            int sum = 0;
            for (int x = i; x > 0; x /= 10) sum += x % 10;
            max = std::max(max, ++size[sum]);
        }
        for (int s : size)
            if (s == max) ++groups;
        return groups;
    }
};
