#pragma once

#include <iterator>
#include <string>

class DeciBinaryPartition {
public:
    int minPartitions(const std::string& n) {
        std::string digits = n;
        int count = 0;
        while (true) {
            bool changed = false;
            for (int i = 0; i < std::ssize(digits); ++i) {
                if (digits[i] == '0') continue;
                --digits[i];
                changed = true;
            }
            if (!changed) return count;
            ++count;
        }
    }
};
