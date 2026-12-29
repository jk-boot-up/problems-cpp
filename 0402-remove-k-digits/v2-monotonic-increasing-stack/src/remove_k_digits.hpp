#pragma once

#include <iterator>
#include <string>

class RemoveKDigits {
public:
    std::string removeKdigits(const std::string& num, int k) {
        std::string stack;
        for (char d : num) {
            while (k > 0 && std::ssize(stack) > 0 && stack.back() > d) {
                stack.pop_back();
                --k;
            }
            stack += d;
        }
        stack.resize(std::ssize(stack) - k);
        int start = 0;
        while (start < std::ssize(stack) - 1 && stack[start] == '0') ++start;
        return std::ssize(stack) == 0 ? "0" : stack.substr(start);
    }
};
