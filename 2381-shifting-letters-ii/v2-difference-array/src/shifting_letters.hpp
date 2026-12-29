#pragma once

#include <iterator>
#include <string>
#include <vector>

class ShiftingLetters {
public:
    std::string shiftingLetters(const std::string& s, const std::vector<std::vector<int>>& shifts) {
        std::vector<int> change(s.size() + 1);
        for (const std::vector<int>& q : shifts) {
            int by = q[2] == 1 ? 1 : -1;
            change[q[0]] += by;
            change[q[1] + 1] -= by;
        }
        std::string out = s;
        int shift = 0;
        for (int i = 0; i < std::ssize(out); ++i) {
            shift += change[i];
            out[i] = static_cast<char>('a' + (((out[i] - 'a' + shift) % 26 + 26) % 26));
        }
        return out;
    }
};
