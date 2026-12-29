#pragma once

#include <cctype>
#include <iterator>
#include <optional>
#include <string>
#include <vector>

#include "string_utils.hpp"

class VowelSpellchecker {
public:
    std::vector<std::string> spellchecker(const std::vector<std::string>& wordlist,
                                          const std::vector<std::string>& queries) {
        std::vector<std::string> out;
        for (const std::string& q : queries) {
            std::optional<std::string> exact, lower, masked;
            for (const std::string& w : wordlist) {
                if (w == q) exact = w;
                if (!lower && toLowerCase(w) == toLowerCase(q)) lower = w;
                if (!masked && similar(w, q)) masked = w;
            }
            out.push_back(exact ? *exact : lower ? *lower : masked.value_or(""));
        }
        return out;
    }

private:
    bool similar(const std::string& a, const std::string& b) {
        if (a.size() != b.size()) return false;
        for (int i = 0; i < std::ssize(a); ++i) {
            int x = std::tolower(a[i]), y = std::tolower(b[i]);
            if (x != y && (!isVowel(x) || !isVowel(y))) return false;
        }
        return true;
    }

    static bool isVowel(int c) { return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'; }
};
