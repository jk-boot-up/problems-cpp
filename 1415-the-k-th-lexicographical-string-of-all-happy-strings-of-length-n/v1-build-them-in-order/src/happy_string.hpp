#pragma once

#include <iterator>
#include <string>

class HappyString {
    int left = 0;

public:
    std::string getHappyString(int n, int k) {
        left = k;
        std::string out;
        return build(out, n) ? out : "";
    }

private:
    bool build(std::string& out, int n) {
        if (std::ssize(out) == n) return --left == 0;
        for (char c = 'a'; c <= 'c'; ++c) {
            if (!out.empty() && out.back() == c) continue;
            out += c;
            if (build(out, n)) return true;
            out.pop_back();
        }
        return false;
    }
};
