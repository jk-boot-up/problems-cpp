#pragma once

#include <algorithm>
#include <string>

class MinRemoveToMakeValid {
public:
    std::string minRemoveToMakeValid(const std::string& s) { return pass(pass(s, '(', ')'), ')', '('); }

private:
    std::string pass(const std::string& text, char partner, char bracket) {
        std::string out;
        int open = 0;
        for (char c : text) {
            if (c == bracket && open == 0) continue;
            if (c == partner) ++open;
            if (c == bracket) --open;
            out += c;
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
