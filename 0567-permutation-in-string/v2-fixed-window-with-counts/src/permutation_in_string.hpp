#pragma once

#include <iterator>
#include <string>
#include <vector>

class PermutationInString {
public:
    bool checkInclusion(const std::string& s1, const std::string& s2) {
        int k = std::ssize(s1);
        if (k > std::ssize(s2)) return false;
        std::vector<int> need(26);
        for (char c : s1) ++need[c - 'a'];
        int zero = 0;
        for (int x : need)
            if (x == 0) ++zero;
        for (int i = 0; i < std::ssize(s2); ++i) {
            zero += update(need, s2[i] - 'a', -1);
            if (i >= k) zero += update(need, s2[i - k] - 'a', 1);
            if (zero == 26) return true;
        }
        return false;
    }

private:
    /** Applies delta and returns the change in the number of zero entries. */
    static int update(std::vector<int>& need, int c, int delta) {
        int before = need[c] == 0 ? 1 : 0;
        need[c] += delta;
        return (need[c] == 0 ? 1 : 0) - before;
    }
};
