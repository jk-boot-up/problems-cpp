#pragma once

#include <string>

class ExcelColumnTitle {
public:
    std::string convertToTitle(int columnNumber) {
        long long index = columnNumber - 1LL, size = 26;
        int length = 1;
        while (index >= size) {
            index -= size;
            size *= 26;
            ++length;
        }
        std::string title(length, '\0');
        for (int i = length - 1; i >= 0; --i) {
            title[i] = static_cast<char>('A' + index % 26);
            index /= 26;
        }
        return title;
    }
};
