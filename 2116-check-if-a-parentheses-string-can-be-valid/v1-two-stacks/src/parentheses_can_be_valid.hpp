#pragma once

#include <iterator>
#include <stack>
#include <string>

class ParenthesesCanBeValid {
public:
    bool canBeValid(const std::string& s, const std::string& locked) {
        if (std::ssize(s) % 2 == 1) return false;
        std::stack<int> open;
        std::stack<int> free;
        for (int i = 0; i < std::ssize(s); ++i) {
            if (locked[i] == '0') free.push(i);
            else if (s[i] == '(') open.push(i);
            else if (!open.empty()) open.pop();
            else if (!free.empty()) free.pop();
            else return false;
        }
        while (!open.empty() && !free.empty() && open.top() < free.top()) {
            open.pop();
            free.pop();
        }
        return open.empty();
    }
};
