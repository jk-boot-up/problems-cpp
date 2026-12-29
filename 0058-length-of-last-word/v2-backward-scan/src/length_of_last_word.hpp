#pragma once

#include <iterator>
#include <string>

class LengthOfLastWord {
public:
    int lengthOfLastWord(const std::string& s) {
        int i = std::ssize(s) - 1;
        while (i >= 0 && s[i] == ' ') {
            --i;
        }
        int length = 0;
        while (i >= 0 && s[i] != ' ') {
            ++length;
            --i;
        }
        return length;
    }
};
