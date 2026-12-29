#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AddBinary {
public:
    std::string addBinary(const std::string& a, const std::string& b) {
        std::string sb;
        int i = std::ssize(a) - 1, j = std::ssize(b) - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += a[i--] - '0';
            if (j >= 0) sum += b[j--] - '0';
            sb += std::to_string(sum % 2);
            carry = sum / 2;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
