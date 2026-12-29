#pragma once

#include <cstdlib>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class InvalidTransactions {
public:
    std::vector<std::string> invalidTransactions(const std::vector<std::string>& transactions) {
        std::vector<std::vector<std::string>> p(transactions.size());
        for (int i = 0; i < std::ssize(p); ++i) p[i] = split(transactions[i], ',');
        std::vector<std::string> invalid;
        for (int i = 0; i < std::ssize(p); ++i) {
            bool bad = std::stoi(p[i][2]) > 1000;
            for (int j = 0; j < std::ssize(p) && !bad; ++j)
                bad =
                    p[i][0] == p[j][0] && p[i][3] != p[j][3] && std::abs(std::stoi(p[i][1]) - std::stoi(p[j][1])) <= 60;
            if (bad) invalid.push_back(transactions[i]);
        }
        return invalid;
    }
};
