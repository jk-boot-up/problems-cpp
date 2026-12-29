#pragma once

#include <iterator>
#include <string>

class ExcelColumnNumber {
public:
    int titleToNumber(const std::string& columnTitle) {
        long long number = 0, power = 1;
        for (int i = std::ssize(columnTitle) - 1; i >= 0; --i) {
            number += (columnTitle[i] - 'A' + 1) * power;
            power *= 26;
        }
        return static_cast<int>(number);
    }
};
