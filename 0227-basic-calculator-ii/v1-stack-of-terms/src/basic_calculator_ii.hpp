#pragma once

#include <cctype>
#include <deque>
#include <iterator>
#include <string>

class BasicCalculatorII {
public:
    int calculate(const std::string& s) {
        std::deque<int> stack;
        int num = 0;
        char op = '+';
        for (int i = 0; i < std::ssize(s); ++i) {
            char c = s[i];
            if (std::isdigit(c)) num = num * 10 + (c - '0');
            if ((!std::isdigit(c) && c != ' ') || i == std::ssize(s) - 1) {
                switch (op) {
                    case '+': stack.push_front(num); break;
                    case '-': stack.push_front(-num); break;
                    case '*': {
                        const int front = stack.front();
                        stack.pop_front();
                        stack.push_front(front * num);
                        break;
                    }
                    default: {
                        const int front2 = stack.front();
                        stack.pop_front();
                        stack.push_front(front2 / num);
                        break;
                    }
                }
                op = c;
                num = 0;
            }
        }
        int sum = 0;
        for (int v : stack) sum += v;
        return sum;
    }
};
