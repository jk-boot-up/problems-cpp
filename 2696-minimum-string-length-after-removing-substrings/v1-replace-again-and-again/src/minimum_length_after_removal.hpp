#pragma once

#include <iterator>
#include <string>

#include "string_utils.hpp"

class MinimumLengthAfterRemoval {
public:
    int minLength(std::string s) {
        while (s.find("AB") != std::string::npos || s.find("CD") != std::string::npos)
            s = replaceAll(replaceAll(s, "AB", ""), "CD", "");
        return std::ssize(s);
    }
};
