#pragma once

#include <algorithm>
#include <cctype>
#include <iterator>
#include <map>
#include <string>

class NumberOfAtoms {
    std::string formula;
    int at = 0;

public:
    std::string countOfAtoms(const std::string& formula) {
        this->formula = formula;
        at = 0;
        std::string out;
        for (const auto& [name, n] : parse()) out += name + (n > 1 ? std::to_string(n) : "");
        return out;
    }

private:
    std::map<std::string, int> parse() {
        std::map<std::string, int> count;
        while (at < std::ssize(formula) && formula[at] != ')') {
            if (formula[at] == '(') {
                ++at;
                std::map<std::string, int> inner = parse();
                ++at;  // the closing bracket
                int times = number();
                for (const auto& [name, n] : inner) count[name] += n * times;
            } else {
                int from = at++;
                while (at < std::ssize(formula) && std::islower(formula[at])) ++at;
                std::string name = formula.substr(from, at - from);
                count[name] += number();
            }
        }
        return count;
    }

    int number() {
        int n = 0;
        while (at < std::ssize(formula) && std::isdigit(formula[at])) n = 10 * n + formula[at++] - '0';
        return std::max(1, n);
    }
};
