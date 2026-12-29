#pragma once

#include <iterator>
#include <string>

class LargestOddNumber {
public:
    std::string largestOddNumber(const std::string& num) {
        int end = std::ssize(num);
        while (end > 0 && (num[end - 1] - '0') % 2 == 0) --end;
        return num.substr(0, end);
    }
};
