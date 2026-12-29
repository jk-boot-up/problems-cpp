#pragma once

#include <cctype>
#include <deque>
#include <iterator>
#include <string>
#include <utility>
#include <vector>

#include "my_hash_map.hpp"

class LispExpression {
    std::string s;
    int at = 0;
    MyHashMap<std::string, std::deque<int>> values;

public:
    int evaluate(const std::string& expression) {
        s = expression;
        at = 0;
        values = {};
        return read();
    }

private:
    int read() {
        if (s[at] != '(') {
            std::string t = token();
            return std::isalpha(t[0]) ? values.at(t).front() : std::stoi(t);
        }
        ++at;
        std::string operation = token();
        int result;
        if (operation == "let") result = let();
        else {
            ++at;
            int a = read();
            ++at;
            int b = read();
            result = (operation == "add") ? a + b : a * b;
        }
        ++at;  // closing parenthesis
        return result;
    }

    int let() {
        std::vector<std::string> assigned;
        int result;
        while (true) {
            ++at;
            if (!std::isalpha(s[at])) {
                result = read();
                break;
            }
            std::string name = token();
            if (s[at] == ')') {
                result = values.at(name).front();
                break;
            }
            ++at;
            int value = read();
            values[name].push_front(value);
            assigned.push_back(std::move(name));
        }
        for (const std::string& name : assigned) values.at(name).pop_front();
        return result;
    }

    std::string token() {
        int from = at;
        while (at < std::ssize(s) && s[at] != ' ' && s[at] != ')') ++at;
        return s.substr(from, at - from);
    }
};
