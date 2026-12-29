#pragma once

#include <cctype>
#include <iterator>
#include <string>
#include <vector>

class WaysToCompute {
public:
    std::vector<int> diffWaysToCompute(const std::string& expression) {
        std::vector<int> out;
        for (int i = 0; i < std::ssize(expression); ++i) {
            char op = expression[i];
            if (std::isdigit(op)) continue;
            for (int a : diffWaysToCompute(expression.substr(0, i)))
                for (int b : diffWaysToCompute(expression.substr(i + 1)))
                    out.push_back(op == '+' ? a + b : op == '-' ? a - b : a * b);
        }
        if (out.empty()) out.push_back(std::stoi(expression));
        return out;
    }
};
