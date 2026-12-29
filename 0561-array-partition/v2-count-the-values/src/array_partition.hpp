#pragma once

#include <iterator>
#include <vector>

class ArrayPartition {
public:
    int arrayPairSum(const std::vector<int>& nums) {
        std::vector<int> count(20'001);
        for (int x : nums) ++count[x + 10'000];
        int sum = 0;
        bool first = true;
        for (int i = 0; i < std::ssize(count); ++i) {
            for (int k = count[i]; k > 0; --k) {
                if (first) sum += i - 10'000;
                first = !first;
            }
        }
        return sum;
    }
};
