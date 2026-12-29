#pragma once

#include <cctype>
#include <iterator>
#include <string>

#include "string_utils.hpp"

class DecodeString {
    std::string s;
    int pos = 0;

public:
    std::string decodeString(const std::string& s) {
        this->s = s;
        pos = 0;
        return decode();
    }

private:
    std::string decode() {
        std::string out;
        while (pos < std::ssize(s) && s[pos] != ']') {
            if (!std::isdigit(s[pos])) {
                out += s[pos++];
                continue;
            }
            int count = 0;
            while (s[pos] != '[') count = 10 * count + s[pos++] - '0';
            ++pos;  // [
            std::string inner = decode();
            ++pos;  // ]
            out += repeat(inner, count);
        }
        return out;
    }
};
