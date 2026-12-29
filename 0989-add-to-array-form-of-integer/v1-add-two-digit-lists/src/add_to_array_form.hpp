#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AddToArrayForm {
public:
    std::vector<int> addToArrayForm(const std::vector<int>& num, int k) {
        std::vector<int> addend;  // the digits of k, lowest first
        for (; k > 0; k /= 10) addend.push_back(k % 10);
        std::vector<int> digits(num.rbegin(), num.rend());  // lowest first as well
        digits.resize(std::max(digits.size(), addend.size()));
        int carry = 0;
        for (int i = 0; i < std::ssize(digits); ++i) {
            int sum = digits[i] + (i < std::ssize(addend) ? addend[i] : 0) + carry;
            digits[i] = sum % 10;
            carry = sum / 10;
        }
        if (carry > 0) digits.push_back(carry);
        return {digits.rbegin(), digits.rend()};
    }
};
