#pragma once

#include <algorithm>
#include <string>

class ExcelColumnTitle {
public:
    std::string convertToTitle(int columnNumber) {
        std::string sb;
        while (columnNumber > 0) {
            --columnNumber;
            sb += static_cast<char>('A' + columnNumber % 26);
            columnNumber /= 26;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
