#pragma once

#include <cctype>
#include <iterator>
#include <string>
#include <vector>

class LetterCasePermutation {
public:
    std::vector<std::string> letterCasePermutation(const std::string& s) {
        std::vector<std::string> out;
        std::string a = s;
        build(a, 0, out);
        return out;
    }

private:
    void build(std::string& a, int i, std::vector<std::string>& out) {
        if (i == std::ssize(a)) {
            out.push_back(a);
            return;
        }
        build(a, i + 1, out);
        if (!std::isalpha(a[i])) return;
        a[i] ^= 32;
        build(a, i + 1, out);
        a[i] ^= 32;
    }
};
