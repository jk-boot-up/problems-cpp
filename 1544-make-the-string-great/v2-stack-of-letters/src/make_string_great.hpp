#pragma once

#include <cstdlib>
#include <iterator>
#include <string>

class MakeStringGreat {
public:
    std::string makeGood(const std::string& s) {
        std::string stack;
        for (char c : s) {
            int n = std::ssize(stack);
            if (n > 0 && std::abs(stack[n - 1] - c) == 'a' - 'A') stack.resize(n - 1);
            else stack += c;
        }
        return stack;
    }
};
