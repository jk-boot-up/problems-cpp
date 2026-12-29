#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AddStrings {
public:
    std::string addStrings(const std::string& num1, const std::string& num2) {
        int n = std::max(static_cast<int>(num1.size()), static_cast<int>(num2.size()));
        std::string a = std::string(n - std::ssize(num1), '0') + num1;
        std::string b = std::string(n - std::ssize(num2), '0') + num2;
        std::string sum(n + 1, '\0');
        int carry = 0;
        for (int i = n - 1; i >= 0; --i) {
            carry += a[i] - '0' + b[i] - '0';
            sum[i + 1] = static_cast<char>('0' + carry % 10);
            carry /= 10;
        }
        sum[0] = '1';
        return carry == 1 ? sum : sum.substr(1, n);
    }
};
