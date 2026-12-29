#pragma once

#include <cctype>
#include <stack>
#include <string>
#include <utility>

#include "string_utils.hpp"

class DecodeString {
public:
    std::string decodeString(const std::string& s) {
        std::stack<int> counts;
        std::stack<std::string> outer;
        std::string cur;
        int k = 0;
        for (char c : s) {
            if (std::isdigit(c)) {
                k = k * 10 + (c - '0');
            } else if (c == '[') {
                counts.push(k);
                outer.push(cur);
                cur = std::string();
                k = 0;
            } else if (c == ']') {
                std::string prev = std::move(outer.top());
                outer.pop();
                prev += repeat(cur, counts.top());
                counts.pop();
                cur = prev;
            } else {
                cur += c;
            }
        }
        return cur;
    }
};
