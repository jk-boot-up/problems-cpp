#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class FindDisappearedNumbers {
public:
    std::vector<int> findDisappearedNumbers(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        for (int x : a) {
            int i = std::abs(x) - 1;
            if (a[i] > 0) a[i] = -a[i];
        }
        std::vector<int> out;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] > 0) out.push_back(i + 1);
        }
        return out;
    }
};
