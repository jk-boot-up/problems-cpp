#pragma once

#include <cstdlib>
#include <vector>

class FindAllDuplicates {
public:
    std::vector<int> findDuplicates(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> out;
        for (int x : a) {
            int i = std::abs(x) - 1;
            if (a[i] < 0) out.push_back(i + 1);
            else a[i] = -a[i];
        }
        return out;
    }
};
