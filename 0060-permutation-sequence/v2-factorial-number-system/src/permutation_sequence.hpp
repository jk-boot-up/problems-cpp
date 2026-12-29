#pragma once

#include <string>
#include <vector>

class PermutationSequence {
public:
    std::string getPermutation(int n, int k) {
        std::vector<int> digits;
        std::vector<int> fact(n + 1);
        fact[0] = 1;
        for (int i = 1; i <= n; ++i) {
            digits.push_back(i);
            fact[i] = fact[i - 1] * i;
        }
        std::string out;
        --k;
        for (int m = n; m >= 1; --m) {
            int block = k / fact[m - 1];
            out += std::to_string(digits[block]);
            digits.erase(digits.begin() + block);
            k %= fact[m - 1];
        }
        return out;
    }
};
