#pragma once

#include <iterator>
#include <stack>
#include <vector>

class FinalPrices {
public:
    std::vector<int> finalPrices(const std::vector<int>& prices) {
        std::vector<int> out = prices;
        std::stack<int> stack;
        for (int j = 0; j < std::ssize(prices); ++j) {
            while (!stack.empty() && prices[stack.top()] >= prices[j]) {
                out[stack.top()] -= prices[j];
                stack.pop();
            }
            stack.push(j);
        }
        return out;
    }
};
