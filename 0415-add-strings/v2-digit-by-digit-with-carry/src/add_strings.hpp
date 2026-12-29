#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AddStrings {
public:
    std::string addStrings(const std::string& num1, const std::string& num2) {
        std::string sb;
        int i = std::ssize(num1) - 1, j = std::ssize(num2) - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += num1[i--] - '0';
            if (j >= 0) sum += num2[j--] - '0';
            sb += static_cast<char>('0' + sum % 10);
            carry = sum / 10;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
