#pragma once

#include <cctype>
#include <stack>
#include <string>

class BasicCalculator {
public:
    int calculate(const std::string& s) {
        std::stack<int> stack;
        int result = 0, number = 0, sign = 1;
        for (char c : s) {
            if (std::isdigit(c)) {
                number = number * 10 + (c - '0');
            } else if (c == '+' || c == '-') {
                result += sign * number;
                number = 0;
                sign = c == '+' ? 1 : -1;
            } else if (c == '(') {
                stack.push(result);
                stack.push(sign);
                result = 0;
                sign = 1;
            } else if (c == ')') {
                result += sign * number;
                number = 0;
                const int top = stack.top();
                stack.pop();
                const int top2 = stack.top();
                stack.pop();
                result = top * result + top2;
            }
        }
        return result + sign * number;
    }
};
