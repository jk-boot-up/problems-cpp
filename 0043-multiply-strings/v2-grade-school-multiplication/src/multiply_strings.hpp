#pragma once

#include <iterator>
#include <string>
#include <vector>

class MultiplyStrings {
public:
    std::string multiply(const std::string& num1, const std::string& num2) {
        int m = std::ssize(num1), n = std::ssize(num2);
        std::vector<int> pos(m + n);
        for (int i = m - 1; i >= 0; --i) {
            for (int j = n - 1; j >= 0; --j) {
                int sum = (num1[i] - '0') * (num2[j] - '0') + pos[i + j + 1];
                pos[i + j + 1] = sum % 10;
                pos[i + j] += sum / 10;
            }
        }
        std::string sb;
        for (int d : pos)
            if (!(sb.empty() && d == 0)) sb += std::to_string(d);
        return sb.empty() ? "0" : sb;
    }
};
