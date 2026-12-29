#pragma once

#include <algorithm>
#include <cctype>
#include <iterator>
#include <map>
#include <stack>
#include <string>

class NumberOfAtoms {
public:
    std::string countOfAtoms(const std::string& formula) {
        std::map<std::string, int> count;
        std::stack<int> multipliers;
        multipliers.push(1);
        int number = 0, place = 1, end = std::ssize(formula);
        for (int i = std::ssize(formula) - 1; i >= 0; --i) {
            char c = formula[i];
            if (std::islower(c)) continue;
            if (std::isdigit(c)) {
                number += (c - '0') * place;
                place *= 10;
                end = i;
                continue;
            }
            int times = std::max(1, number) * multipliers.top();
            if (c == ')') multipliers.push(times);
            else if (c == '(') multipliers.pop();
            else count[formula.substr(i, end - i)] += times;
            number = 0;
            place = 1;
            end = i;
        }
        std::string out;
        for (const auto& [name, n] : count) out += name + (n > 1 ? std::to_string(n) : "");
        return out;
    }
};
