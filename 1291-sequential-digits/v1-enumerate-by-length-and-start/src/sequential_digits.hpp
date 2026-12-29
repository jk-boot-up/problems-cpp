#pragma once

#include <string>
#include <vector>

class SequentialDigits {
public:
    std::vector<int> sequentialDigits(int low, int high) {
        std::string digits = "123456789";
        std::vector<int> out;
        for (int len = 2; len <= 9; ++len)
            for (int start = 0; start + len <= 9; ++start) {
                int v = std::stoi(digits.substr(start, len));
                if (v >= low && v <= high) out.push_back(v);
            }
        return out;
    }
};
