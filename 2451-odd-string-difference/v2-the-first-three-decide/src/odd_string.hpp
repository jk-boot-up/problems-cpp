#pragma once

#include <iterator>
#include <string>
#include <vector>

class OddString {
public:
    std::string oddString(const std::vector<std::string>& words) {
        if (!same(words[0], words[1])) return same(words[0], words[2]) ? words[1] : words[0];
        int i = 2;
        while (same(words[0], words[i])) ++i;
        return words[i];
    }

private:
    bool same(const std::string& a, const std::string& b) {
        int shift = a[0] - b[0];
        for (int i = 1; i < std::ssize(a); ++i)
            if (a[i] - b[i] != shift) return false;
        return true;
    }
};
