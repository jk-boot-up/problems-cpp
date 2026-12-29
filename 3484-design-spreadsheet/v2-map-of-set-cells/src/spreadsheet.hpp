#pragma once

#include <cctype>
#include <cstddef>
#include <string>

#include "my_hash_map.hpp"

class Spreadsheet {
    MyHashMap<std::string, int> cells;

public:
    explicit Spreadsheet(int /* rows */) {}

    void setCell(const std::string& cell, int value) { cells[cell] = value; }

    void resetCell(const std::string& cell) { cells.erase(cell); }

    int getValue(const std::string& formula) {
        std::size_t plus = formula.find('+');
        return operand(formula.substr(1, plus - 1)) + operand(formula.substr(plus + 1));
    }

private:
    int operand(const std::string& s) { return std::isalpha(s[0]) ? cells.getOrDefault(s, 0) : std::stoi(s); }
};
