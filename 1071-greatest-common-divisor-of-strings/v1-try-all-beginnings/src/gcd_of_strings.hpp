#pragma once

#include <algorithm>
#include <iterator>
#include <string>

#include "string_utils.hpp"

class GcdOfStrings {
public:
    std::string gcdOfStrings(const std::string& str1, const std::string& str2) {
        for (int length = std::min(static_cast<int>(str1.size()), static_cast<int>(str2.size())); length > 0;
             --length) {
            std::string part = str1.substr(0, length);
            if (divides(part, str1) && divides(part, str2)) return part;
        }
        return "";
    }

private:
    bool divides(const std::string& part, const std::string& text) {
        return std::ssize(text) % std::ssize(part) == 0 &&
               repeat(part, static_cast<int>(text.size()) / static_cast<int>(part.size())) == text;
    }
};
