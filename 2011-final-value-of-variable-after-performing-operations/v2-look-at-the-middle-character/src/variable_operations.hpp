#pragma once

#include <string>
#include <vector>

class VariableOperations {
public:
    int finalValueAfterOperations(const std::vector<std::string>& operations) {
        int x = 0;
        for (const std::string& operation : operations) x += 44 - operation[1];
        return x;
    }
};
