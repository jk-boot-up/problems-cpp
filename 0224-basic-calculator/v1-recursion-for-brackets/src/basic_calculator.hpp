#pragma once

#include <cctype>
#include <iterator>
#include <string>

class BasicCalculator {
    std::string s;
    int pos = 0;

public:
    int calculate(const std::string& s) {
        this->s = s;
        pos = 0;
        return sum();
    }

private:
    int sum() {
        int total = 0, sign = 1;
        while (pos < std::ssize(s)) {
            char c = s[pos++];
            if (c == ')') break;
            if (c == '+') sign = 1;
            if (c == '-') sign = -1;
            if (c == '(') total += sign * sum();
            if (std::isdigit(c)) {
                int number = c - '0';
                while (pos < std::ssize(s) && std::isdigit(s[pos])) number = 10 * number + (s[pos++] - '0');
                total += sign * number;
            }
        }
        return total;
    }
};
