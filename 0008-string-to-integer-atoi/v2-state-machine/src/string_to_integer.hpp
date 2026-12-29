#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <string>
#include <vector>

class StringToInteger {
    static constexpr int START = 0;
    static constexpr int SIGN = 1;
    static constexpr int NUMBER = 2;
    static constexpr int END = 3;
    inline static const std::vector<std::vector<int>> NEXT = {
        {START, SIGN, NUMBER, END}, {END, END, NUMBER, END}, {END, END, NUMBER, END}};

public:
    int myAtoi(const std::string& s) {
        int state = START, sign = 1;
        long long value = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            int kind = c == ' ' ? 0 : c == '+' || c == '-' ? 1 : c >= '0' && c <= '9' ? 2 : 3;
            state = NEXT[state][kind];
            if (state == END) break;
            if (state == SIGN && c == '-') sign = -1;
            if (state == NUMBER) value = std::min(10 * value + c - '0', sign > 0 ? INT_MAX : 1LL + INT_MAX);
        }
        return static_cast<int>(sign * value);
    }
};
