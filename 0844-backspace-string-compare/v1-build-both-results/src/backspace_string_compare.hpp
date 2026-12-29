#pragma once

#include <string>

class BackspaceStringCompare {
public:
    bool backspaceCompare(const std::string& s, const std::string& t) { return typed(s) == typed(t); }

private:
    std::string typed(const std::string& text) {
        std::string out;
        for (char c : text) {
            if (c != '#') out += c;
            else if (!out.empty()) out.pop_back();
        }
        return out;
    }
};
