#pragma once

#include <string>
#include <vector>

class RobotWithString {
public:
    std::string robotWithString(const std::string& s) {
        std::vector<int> left(27);
        for (char c : s) ++left[c - 'a'];
        left[26] = 1;
        std::string stack;
        std::string paper;
        int min = 0;
        for (char c : s) {
            stack += c;
            --left[c - 'a'];
            while (left[min] == 0) ++min;
            while (!stack.empty() && stack.back() - 'a' <= min) {
                paper += stack.back();
                stack.pop_back();
            }
        }
        return paper;
    }
};
