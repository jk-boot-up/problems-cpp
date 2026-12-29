#pragma once

#include <iterator>
#include <string>

class ParenthesesCanBeValid {
public:
    bool canBeValid(const std::string& s, const std::string& locked) {
        if (std::ssize(s) % 2 == 1) return false;
        int low = 0, high = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            bool free = locked[i] == '0', open = s[i] == '(';
            low += open && !free ? 1 : -1;
            high += open || free ? 1 : -1;
            if (high < 0) return false;
            if (low < 0) low += 2;
        }
        return low == 0;
    }
};
