#pragma once

#include <iterator>
#include <string>

class SmallestLetterGreaterThanTarget {
public:
    char nextGreatestLetter(const std::string& letters, char target) {
        int lo = 0, hi = std::ssize(letters);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid;
        }
        return letters[lo % std::ssize(letters)];
    }
};
