#pragma once

#include <iterator>
#include <string>

class BackspaceStringCompare {
public:
    bool backspaceCompare(const std::string& s, const std::string& t) {
        int i = std::ssize(s) - 1, j = std::ssize(t) - 1;
        while (true) {
            i = nextValid(s, i);
            j = nextValid(t, j);
            if (i < 0 || j < 0) return i < 0 && j < 0;
            if (s[i--] != t[j--]) return false;
        }
    }

private:
    /** Index of the next character (from the right) that survives the backspaces, or -1. */
    static int nextValid(const std::string& s, int i) {
        int skip = 0;
        while (i >= 0) {
            if (s[i] == '#') ++skip;
            else if (skip > 0) --skip;
            else break;
            --i;
        }
        return i;
    }
};
