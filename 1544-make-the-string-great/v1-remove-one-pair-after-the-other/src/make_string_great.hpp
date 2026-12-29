#pragma once

#include <cstdlib>
#include <iterator>
#include <string>

class MakeStringGreat {
public:
    std::string makeGood(const std::string& s) {
        std::string text = s;
        int i = 1;
        while (i < std::ssize(text)) {
            if (std::abs(text[i] - text[i - 1]) == 32) {
                text.erase(i - 1, i + 1 - (i - 1));
                i = 1;
            } else {
                ++i;
            }
        }
        return text;
    }
};
