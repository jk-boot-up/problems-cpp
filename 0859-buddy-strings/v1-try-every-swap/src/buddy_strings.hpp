#pragma once

#include <iterator>
#include <string>
#include <utility>

class BuddyStrings {
public:
    bool buddyStrings(const std::string& s, const std::string& goal) {
        std::string a = s;
        std::string g = goal;
        for (int i = 0; i < std::ssize(a); ++i) {
            for (int j = i + 1; j < std::ssize(a); ++j) {
                swap(a, i, j);
                if (a == g) return true;
                swap(a, i, j);
            }
        }
        return false;
    }

private:
    void swap(std::string& a, int i, int j) { std::swap(a[i], a[j]); }
};
