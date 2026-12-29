#pragma once

#include <iterator>
#include <vector>

class GoodMeals {
public:
    int countPairs(const std::vector<int>& deliciousness) {
        long long meals = 0;
        for (int i = 0; i < std::ssize(deliciousness); ++i) {
            for (int j = 0; j < i; ++j) {
                int sum = deliciousness[i] + deliciousness[j];
                if (sum > 0 && (sum & (sum - 1)) == 0) ++meals;
            }
        }
        return static_cast<int>(meals % 1'000'000'007);
    }
};
