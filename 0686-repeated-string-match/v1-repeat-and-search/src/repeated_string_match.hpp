#pragma once

#include <iterator>
#include <string>

#include "string_utils.hpp"

class RepeatedStringMatch {
public:
    int repeatedStringMatch(const std::string& a, const std::string& b) {
        int copies = (std::ssize(b) + std::ssize(a) - 1) / std::ssize(a);
        if (repeat(a, copies).find(b) != std::string::npos) return copies;
        return (repeat(a, copies + 1).find(b) != std::string::npos) ? copies + 1 : -1;
    }
};
