#pragma once

#include <string>

class ProductMinusSum {
public:
    int subtractProductAndSum(int n) {
        int product = 1, sum = 0;
        for (char c : std::to_string(n)) {
            product *= c - '0';
            sum += c - '0';
        }
        return product - sum;
    }
};
