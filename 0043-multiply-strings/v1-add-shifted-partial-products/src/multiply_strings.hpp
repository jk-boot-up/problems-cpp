#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MultiplyStrings {
public:
    std::string multiply(const std::string& num1, const std::string& num2) {
        if (num1 == "0" || num2 == "0") return "0";
        std::string total = "";
        for (char digit : num2) {
            total += "0";
            for (int times = digit - '0'; times > 0; --times) total = add(total, num1);
        }
        int start = 0;
        while (total[start] == '0') ++start;
        return total.substr(start);
    }

private:
    std::string add(const std::string& a, const std::string& b) {
        std::string sum;
        int carry = 0;
        for (int i = std::ssize(a) - 1, j = std::ssize(b) - 1; i >= 0 || j >= 0 || carry > 0; --i, --j) {
            if (i >= 0) carry += a[i] - '0';
            if (j >= 0) carry += b[j] - '0';
            sum += std::to_string(carry % 10);
            carry /= 10;
        }
        std::reverse(sum.begin(), sum.end());
        return sum;
    }
};
