#pragma once

#include <iterator>
#include <string>
#include <vector>

class UniqueEmails {
public:
    int numUniqueEmails(const std::vector<std::string>& emails) {
        int count = 0;
        for (int i = 0; i < std::ssize(emails); ++i) {
            int j = 0;
            while (j < i && !same(emails[i], emails[j])) ++j;
            if (j == i) ++count;
        }
        return count;
    }

private:
    bool same(const std::string& a, const std::string& b) {
        int i = 0, j = 0;
        while (true) {
            i = skip(a, i);
            j = skip(b, j);
            if (a[i] != b[j]) return false;
            if (a[i] == '@') return a.substr(i) == b.substr(j);
            ++i;
            ++j;
        }
    }

    int skip(const std::string& s, int i) {
        while (s[i] == '.') ++i;
        return s[i] == '+' ? static_cast<int>(s.find('@')) : i;
    }
};
