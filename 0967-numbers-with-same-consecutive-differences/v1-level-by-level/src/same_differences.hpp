#pragma once

#include <utility>
#include <vector>

class SameDifferences {
public:
    std::vector<int> numsSameConsecDiff(int n, int k) {
        std::vector<int> level = {1, 2, 3, 4, 5, 6, 7, 8, 9};
        for (int length = 2; length <= n; ++length) {
            std::vector<int> next;
            for (int number : level) {
                int last = number % 10;
                if (last >= k) next.push_back(10 * number + last - k);
                if (k > 0 && last + k <= 9) next.push_back(10 * number + last + k);
            }
            level = std::move(next);
        }
        return level;
    }
};
