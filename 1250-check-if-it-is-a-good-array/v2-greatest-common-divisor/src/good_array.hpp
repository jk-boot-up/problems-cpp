#pragma once

#include <vector>

class GoodArray {
public:
    bool isGoodArray(const std::vector<int>& nums) {
        int gcd = 0;
        for (int x : nums) {
            while (x > 0) {
                int rest = gcd % x;
                gcd = x;
                x = rest;
            }
            if (gcd == 1) return true;
        }
        return false;
    }
};
