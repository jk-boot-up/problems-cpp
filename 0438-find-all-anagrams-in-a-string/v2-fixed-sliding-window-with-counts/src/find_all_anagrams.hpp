#pragma once

#include <iterator>
#include <string>
#include <vector>

class FindAllAnagrams {
public:
    std::vector<int> findAnagrams(const std::string& s, const std::string& p) {
        std::vector<int> out;
        if (std::ssize(p) > std::ssize(s)) return out;
        std::vector<int> need(26);
        for (char c : p) ++need[c - 'a'];
        int diff = 0;
        for (int x : need)
            if (x != 0) ++diff;
        for (int i = 0; i < std::ssize(s); ++i) {
            diff += change(need, s[i] - 'a', -1);
            if (i >= std::ssize(p)) diff += change(need, s[i - std::ssize(p)] - 'a', 1);
            if (i >= std::ssize(p) - 1 && diff == 0) out.push_back(i - static_cast<int>(p.size()) + 1);
        }
        return out;
    }

private:
    /** Applies delta to need[c] and returns how the number of non-zero entries changed. */
    static int change(std::vector<int>& need, int c, int delta) {
        int before = need[c] != 0 ? 1 : 0;
        need[c] += delta;
        return (need[c] != 0 ? 1 : 0) - before;
    }
};
