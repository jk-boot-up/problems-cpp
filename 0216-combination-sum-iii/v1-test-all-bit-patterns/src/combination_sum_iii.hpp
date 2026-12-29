#pragma once

#include <bit>
#include <vector>

class CombinationSumIII {
public:
    std::vector<std::vector<int>> combinationSum3(int k, int n) {
        std::vector<std::vector<int>> out;
        for (int mask = 511; mask > 0; --mask) {
            if (std::popcount(static_cast<unsigned>(mask)) != k) continue;
            std::vector<int> digits;
            int sum = 0;
            for (int digit = 1; digit <= 9; ++digit) {
                if (((mask >> (9 - digit)) & 1) == 0) continue;
                digits.push_back(digit);
                sum += digit;
            }
            if (sum == n) out.push_back(digits);
        }
        return out;
    }
};
