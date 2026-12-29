#pragma once

#include <cctype>
#include <iterator>
#include <string>

class ClearDigits {
public:
    std::string clearDigits(const std::string& s) {
        std::string text = s;
        for (int i = 0; i < std::ssize(text);) {
            if (std::isdigit(text[i])) {
                text.erase(i - 1, 2);
                i = 0;
            } else ++i;
        }
        return text;
    }
};
