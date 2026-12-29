#pragma once

#include <iterator>
#include <string>

class LongPressedName {
public:
    bool isLongPressedName(const std::string& name, const std::string& typed) {
        int i = 0;
        for (int j = 0; j < std::ssize(typed); ++j) {
            if (i < std::ssize(name) && name[i] == typed[j]) ++i;
            else if (j == 0 || typed[j] != typed[j - 1]) return false;
        }
        return i == std::ssize(name);
    }
};
