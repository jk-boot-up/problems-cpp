#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PairRemoval {
public:
    int minimumPairRemoval(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        for (int operations = 0;; ++operations) {
            if (std::is_sorted(list.begin(), list.end())) return operations;
            int best = 0;
            for (int i = 0; i + 1 < std::ssize(list); ++i) {
                if (list[i] + list[i + 1] < list[best] + list[best + 1]) best = i;
            }
            list[best] += list[best + 1];
            list.erase(list.begin() + best + 1);
        }
    }
};
