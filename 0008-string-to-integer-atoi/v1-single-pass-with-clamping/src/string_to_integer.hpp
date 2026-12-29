#pragma once

#include <cctype>
#include <climits>
#include <iterator>
#include <string>

class StringToInteger {
public:
    int myAtoi(const std::string& s) {
        int i = 0, n = std::ssize(s), sign = 1, result = 0;
        while (i < n && s[i] == ' ') ++i;
        if (i < n && (s[i] == '+' || s[i] == '-')) sign = s[i++] == '-' ? -1 : 1;
        while (i < n && std::isdigit(s[i])) {
            int d = s[i++] - '0';
            if (result > (INT_MAX - d) / 10) return sign == 1 ? INT_MAX : INT_MIN;
            result = result * 10 + d;
        }
        return sign * result;
    }
};
