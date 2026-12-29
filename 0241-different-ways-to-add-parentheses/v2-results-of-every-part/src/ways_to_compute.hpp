#pragma once

#include <cctype>
#include <iterator>
#include <string>
#include <vector>

class WaysToCompute {
public:
    std::vector<int> diffWaysToCompute(const std::string& expression) {
        std::vector<int> numbers;
        std::string operators;
        for (int i = 0; i < std::ssize(expression);) {
            int number = 0;
            while (i < std::ssize(expression) && std::isdigit(expression[i])) {
                number = number * 10 + (expression[i++] - '0');
            }
            numbers.push_back(number);
            if (i < std::ssize(expression)) operators += expression[i++];
        }
        int n = std::ssize(numbers);
        std::vector<std::vector<std::vector<int>>> ways(n, std::vector<std::vector<int>>(n));
        for (int i = 0; i < n; ++i) ways[i][i].push_back(numbers[i]);
        for (int width = 1; width < n; ++width) {
            for (int i = 0; i + width < n; ++i) {
                for (int k = i; k < i + width; ++k) {
                    for (int a : ways[i][k]) {
                        for (int b : ways[k + 1][i + width]) {
                            char op = operators[k];
                            ways[i][i + width].push_back(op == '+' ? a + b : op == '-' ? a - b : a * b);
                        }
                    }
                }
            }
        }
        return ways[0][n - 1];
    }
};
