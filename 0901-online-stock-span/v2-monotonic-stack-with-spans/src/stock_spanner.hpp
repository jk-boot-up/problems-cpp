#pragma once

#include <stack>
#include <utility>
#include <vector>

class StockSpanner {
    std::stack<std::vector<int>> stack;  // {price, span}

public:
    int next(int price) {
        int span = 1;
        while (!stack.empty() && stack.top()[0] <= price) {
            span += std::move(stack.top())[1];
            stack.pop();
        }
        stack.push({price, span});
        return span;
    }
};
