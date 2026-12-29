#pragma once

#include <cctype>
#include <iterator>
#include <string>

class BasicCalculatorII {
public:
    int calculate(const std::string& s) {
        long long result = 0, last = 0, num = 0;
        char op = '+';
        for (int i = 0; i <= std::ssize(s); ++i) {
            char c = i < std::ssize(s) ? s[i] : '+';
            if (c == ' ') continue;
            if (std::isdigit(c)) {
                num = num * 10 + (c - '0');
                continue;
            }
            switch (op) {
                case '+':
                    result += last;
                    last = num;
                    break;
                case '-':
                    result += last;
                    last = -num;
                    break;
                case '*': last = last * num; break;
                default: last = last / num; break;
            }
            op = c;
            num = 0;
        }
        return static_cast<int>(result + last);
    }
};
