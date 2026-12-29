#pragma once

#include <stdexcept>
#include <string>
#include <vector>

class VariableOperations {
public:
    int finalValueAfterOperations(const std::vector<std::string>& operations) {
        int x = 0;
        for (const std::string& operation : operations) {
            if (operation == "++X" || operation == "X++") {
                ++x;
            } else if (operation == "--X" || operation == "X--") {
                --x;
            } else {
                throw std::invalid_argument(operation);
            }
        }
        return x;
    }
};
