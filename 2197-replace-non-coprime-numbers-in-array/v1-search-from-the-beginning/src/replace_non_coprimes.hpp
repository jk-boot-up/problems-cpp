#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class ReplaceNonCoprimes {
public:
    std::vector<int> replaceNonCoprimes(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        for (int i = 0; i + 1 < std::ssize(list); ++i) {
            int gcd = std::gcd(list[i], list[i + 1]);
            if (gcd == 1) continue;
            list[i] = list[i] / gcd * list[i + 1];
            list.erase(list.begin() + i + 1);
            i = -1;  // start over
        }
        return list;
    }
};
