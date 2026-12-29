#pragma once

#include <algorithm>
#include <vector>

class CalculateTax {
public:
    double calculateTax(const std::vector<std::vector<int>>& brackets, int income) {
        int tax = 0, limit = 0, rate = 0;
        for (const std::vector<int>& b : brackets) {
            tax += std::max(0, income - limit) * (b[1] - rate);
            limit = b[0];
            rate = b[1];
        }
        return tax / 100.0;
    }
};
