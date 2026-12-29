#pragma once

#include <iterator>
#include <string>

#include "string_utils.hpp"

class ValidParentheses {
public:
    bool isValid(std::string s) {
        int before;
        do {
            before = std::ssize(s);
            s = replaceAll(replaceAll(replaceAll(s, "()", ""), "[]", ""), "{}", "");
        } while (std::ssize(s) < before);
        return s.empty();
    }
};
