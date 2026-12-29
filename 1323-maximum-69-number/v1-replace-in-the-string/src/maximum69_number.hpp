#pragma once

#include <cstddef>
#include <string>

class Maximum69Number {
public:
    int maximum69Number(int num) {
        std::string digits = std::to_string(num);
        std::size_t six = digits.find('6');
        if (six != std::string::npos) digits[six] = '9';
        return std::stoi(digits);
    }
};
