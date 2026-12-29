#pragma once

#include <cctype>
#include <iterator>
#include <string>

class ValidNumber {
public:
    bool isNumber(const std::string& s) {
        bool digits = false, dot = false, exp = false;
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (std::isdigit(c)) {
                digits = true;
            } else if (c == '+' || c == '-') {
                if (i > 0 && s[i - 1] != 'e' && s[i - 1] != 'E') return false;
            } else if (c == '.') {
                if (dot || exp) return false;
                dot = true;
            } else if (c == 'e' || c == 'E') {
                if (exp || !digits) return false;
                exp = true;
                digits = false;
            } else {
                return false;
            }
        }
        return digits;
    }
};
