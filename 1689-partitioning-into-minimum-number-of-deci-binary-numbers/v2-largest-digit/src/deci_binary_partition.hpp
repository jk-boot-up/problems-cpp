#pragma once

#include <algorithm>
#include <string>

class DeciBinaryPartition {
public:
    int minPartitions(const std::string& n) {
        int largest = 0;
        for (char c : n) largest = std::max(largest, c - '0');
        return largest;
    }
};
