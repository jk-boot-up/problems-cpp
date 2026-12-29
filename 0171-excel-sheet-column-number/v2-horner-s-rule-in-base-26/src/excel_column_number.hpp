#pragma once

#include <iterator>
#include <string>

class ExcelColumnNumber {
public:
    int titleToNumber(const std::string& columnTitle) {
        int result = 0;
        for (int i = 0; i < std::ssize(columnTitle); ++i) result = result * 26 + (columnTitle[i] - 'A' + 1);
        return result;
    }
};
