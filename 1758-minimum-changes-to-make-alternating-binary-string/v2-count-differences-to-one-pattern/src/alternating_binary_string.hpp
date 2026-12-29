#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class AlternatingBinaryString {
public:
    int minOperations(const std::string& s) {
        int wrong = 0;
        for (int i = 0; i < std::ssize(s); ++i)
            if (s[i] - '0' != i % 2) ++wrong;
        return std::min(wrong, static_cast<int>(s.size()) - wrong);
    }
};
