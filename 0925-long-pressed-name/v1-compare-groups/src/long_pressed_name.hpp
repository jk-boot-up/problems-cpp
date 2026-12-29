#pragma once

#include <iterator>
#include <string>
#include <vector>

class LongPressedName {
public:
    bool isLongPressedName(const std::string& name, const std::string& typed) {
        std::vector<std::vector<int>> a = groups(name);
        std::vector<std::vector<int>> b = groups(typed);
        if (std::ssize(a) != std::ssize(b)) return false;
        for (int i = 0; i < std::ssize(a); ++i)
            if (a[i][0] != b[i][0] || a[i][1] > b[i][1]) return false;
        return true;
    }

private:
    std::vector<std::vector<int>> groups(const std::string& s) {
        std::vector<std::vector<int>> out;  // character, length
        for (char c : s) {
            if (out.empty() || out.back()[0] != c) out.push_back({c, 0});
            ++out.back()[1];
        }
        return out;
    }
};
