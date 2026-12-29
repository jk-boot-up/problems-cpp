#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class MaximumGain {
    int gain = 0;

public:
    int maximumGain(const std::string& s, int x, int y) {
        gain = 0;
        std::string high = x >= y ? std::string("ab") : "ba";
        std::string low = x >= y ? std::string("ba") : "ab";
        remove(remove(s, high, std::max(x, y)), low, std::min(x, y));
        return gain;
    }

private:
    std::string remove(const std::string& s, const std::string& pair, int points) {
        std::string stack;
        for (char c : s) {
            int top = std::ssize(stack) - 1;
            if (top >= 0 && stack[top] == pair[0] && c == pair[1]) {
                stack.resize(top);
                gain += points;
            } else stack += c;
        }
        return stack;
    }
};
