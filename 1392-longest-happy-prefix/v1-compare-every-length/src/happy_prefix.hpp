#pragma once

#include <iterator>
#include <string>

class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        int length = std::ssize(s) - 1;
        while (length > 0 && s.compare(0, length, s, s.size() - length, length) != 0) --length;
        return s.substr(0, length);
    }
};
