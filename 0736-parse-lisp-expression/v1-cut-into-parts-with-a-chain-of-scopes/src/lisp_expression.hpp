#pragma once

#include <cctype>
#include <iterator>
#include <string>
#include <vector>

#include "my_hash_map.hpp"

class LispExpression {
    struct Scope {
        MyHashMap<std::string, int> values;
        const Scope* outer = nullptr;

        int get(const std::string& name) const {
            return values.contains(name) || outer == nullptr ? values.at(name) : outer->get(name);
        }
    };

public:
    int evaluate(const std::string& expression) { return evaluate(expression, Scope{}); }

private:
    int evaluate(const std::string& e, const Scope& scope) {
        if (e[0] != '(') return std::isalpha(e[0]) ? scope.get(e) : std::stoi(e);
        std::vector<std::string> parts = tokens(e.substr(1, e.size() - 2));
        if (parts[0] != "let") {
            int a = evaluate(parts[1], scope), b = evaluate(parts[2], scope);
            return parts[0] == "add" ? a + b : a * b;
        }
        Scope inner{{}, &scope};
        for (int i = 1; i + 1 < std::ssize(parts); i += 2) inner.values[parts[i]] = evaluate(parts[i + 1], inner);
        return evaluate(parts.back(), inner);
    }

    /** Splits at the spaces that are not inside brackets. */
    std::vector<std::string> tokens(const std::string& s) {
        std::vector<std::string> parts;
        int depth = 0, from = 0;
        for (int i = 0; i <= std::ssize(s); ++i) {
            if (i == std::ssize(s) || (s[i] == ' ' && depth == 0)) {
                parts.push_back(s.substr(from, i - from));
                from = i + 1;
            } else if (s[i] == '(') {
                ++depth;
            } else if (s[i] == ')') {
                --depth;
            }
        }
        return parts;
    }
};
