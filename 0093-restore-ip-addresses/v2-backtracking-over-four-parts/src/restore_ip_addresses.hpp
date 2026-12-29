#pragma once

#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class RestoreIPAddresses {
public:
    std::vector<std::string> restoreIpAddresses(const std::string& s) {
        std::vector<std::string> out;
        std::vector<std::string> parts;
        backtrack(s, 0, parts, out);
        return out;
    }

private:
    void backtrack(const std::string& s, int i, std::vector<std::string>& parts, std::vector<std::string>& out) {
        if (std::ssize(parts) == 4) {
            if (i == std::ssize(s)) out.push_back(join(parts, "."));
            return;
        }
        for (int len = 1; len <= 3 && i + len <= std::ssize(s); ++len) {
            std::string part = s.substr(i, len);
            if ((std::ssize(part) > 1 && part[0] == '0') || std::stoi(part) > 255) break;
            parts.push_back(part);
            backtrack(s, i + len, parts, out);
            parts.pop_back();
        }
    }
};
