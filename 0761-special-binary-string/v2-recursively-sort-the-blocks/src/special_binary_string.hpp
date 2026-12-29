#pragma once

#include <algorithm>
#include <functional>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class SpecialBinaryString {
public:
    std::string makeLargestSpecial(const std::string& s) {
        std::vector<std::string> blocks;
        for (int i = 0, start = 0, open = 0; i < std::ssize(s); ++i) {
            open += s[i] == '1' ? 1 : -1;
            if (open == 0) {
                blocks.push_back("1" + makeLargestSpecial(s.substr(start + 1, i - start - 1)) + "0");
                start = i + 1;
            }
        }
        std::sort(blocks.begin(), blocks.end(), std::greater<>());
        return join(blocks, "");
    }
};
