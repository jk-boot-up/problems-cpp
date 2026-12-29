#pragma once

#include <deque>
#include <stack>
#include <string>
#include <utility>

class BrowserHistory {
    std::stack<std::string> behind;
    std::deque<std::string> ahead;
    std::string current;

public:
    explicit BrowserHistory(const std::string& homepage) { current = homepage; }

    void visit(const std::string& url) {
        behind.push(current);
        current = url;
        ahead.clear();
    }

    std::string back(int steps) {
        for (; steps > 0 && !behind.empty(); --steps) {
            ahead.push_front(current);
            current = std::move(behind.top());
            behind.pop();
        }
        return current;
    }

    std::string forward(int steps) {
        for (; steps > 0 && !ahead.empty(); --steps) {
            behind.push(current);
            current = std::move(ahead.front());
            ahead.pop_front();
        }
        return current;
    }
};
