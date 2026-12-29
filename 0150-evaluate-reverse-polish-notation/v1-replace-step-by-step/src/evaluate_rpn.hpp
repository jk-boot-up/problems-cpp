#pragma once

#include <iterator>
#include <string>
#include <vector>

class EvaluateRPN {
public:
    int evalRPN(const std::vector<std::string>& tokens) {
        std::vector<std::string> list = tokens;
        int i = 0;
        while (std::ssize(list) > 1) {
            while (std::string("+-*/").find(list[i]) == std::string::npos) ++i;
            int a = std::stoi(list[i - 2]), b = std::stoi(list[i - 1]);
            int value;
            if (list[i] == "+") {
                value = a + b;
            } else if (list[i] == "-") {
                value = a - b;
            } else if (list[i] == "*") {
                value = a * b;
            } else {
                value = a / b;
            }
            list[i - 2] = std::to_string(value);
            list.erase(list.begin() + i - 1, list.begin() + i + 1);
            --i;
        }
        return std::stoi(list.front());
    }
};
