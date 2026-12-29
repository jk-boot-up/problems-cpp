#pragma once

#include <algorithm>
#include <vector>

class CalculateTax {
public:
    double calculateTax(const std::vector<std::vector<int>>& brackets, int income) {
        int tax = 0, lower = 0;
        for (const std::vector<int>& b : brackets) {
            if (income <= lower) break;
            tax += (std::min(b[0], income) - lower) * b[1];
            lower = b[0];
        }
        return tax / 100.0;
    }
};
