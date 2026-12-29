#pragma once

#include <algorithm>
#include <cstdlib>
#include <string>
#include <vector>

class FractionToDecimal {
public:
    std::string fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        long long a = std::abs(static_cast<long long>(numerator)), b = std::abs(static_cast<long long>(denominator));
        std::string whole = ((numerator < 0) != (denominator < 0) ? "-" : "") + std::to_string(a / b);
        std::vector<long long> remainders;
        std::string digits;
        long long rest = a % b;
        while (rest != 0) {
            auto first = std::find(remainders.begin(), remainders.end(), rest);
            if (first != remainders.end()) {
                digits.insert(first - remainders.begin(), "(");
                digits += ')';
                break;
            }
            remainders.push_back(rest);
            digits += std::to_string(10 * rest / b);
            rest = 10 * rest % b;
        }
        return digits.empty() ? whole : whole + "." + digits;
    }
};
