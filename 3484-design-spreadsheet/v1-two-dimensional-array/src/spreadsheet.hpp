#pragma once

#include <cctype>
#include <string>
#include <vector>

#include "string_utils.hpp"

class Spreadsheet {
    std::vector<std::vector<int>> sheet;

public:
    explicit Spreadsheet(int rows) { sheet = std::vector<std::vector<int>>(rows + 1, std::vector<int>(26)); }

    void setCell(const std::string& cell, int value) { sheet[std::stoi(cell.substr(1))][cell[0] - 'A'] = value; }

    void resetCell(const std::string& cell) { setCell(cell, 0); }

    int getValue(const std::string& formula) {
        int sum = 0;
        for (const std::string& s : split(formula.substr(1), '+'))
            sum += std::isalpha(s[0]) ? sheet[std::stoi(s.substr(1))][s[0] - 'A'] : std::stoi(s);
        return sum;
    }
};
