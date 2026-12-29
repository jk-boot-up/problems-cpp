#pragma once

#include <iterator>
#include <string>
#include <vector>

class RemoveOccurrences {
public:
    std::string removeOccurrences(const std::string& s, const std::string& part) {
        int m = std::ssize(part);
        std::vector<int> fail(m);
        std::vector<int> matched(s.size() + 1);
        for (int i = 1, k = 0; i < m; ++i) {
            while (k > 0 && part[i] != part[k]) k = fail[k - 1];
            if (part[i] == part[k]) ++k;
            fail[i] = k;
        }
        std::string out;
        for (char c : s) {
            int k = matched[std::ssize(out)];
            while (k > 0 && c != part[k]) k = fail[k - 1];
            if (c == part[k]) ++k;
            out += c;
            if (k == m) out.resize(std::ssize(out) - m);
            else matched[std::ssize(out)] = k;
        }
        return out;
    }
};
