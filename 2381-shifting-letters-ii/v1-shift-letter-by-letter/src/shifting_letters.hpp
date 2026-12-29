#pragma once

#include <string>
#include <vector>

class ShiftingLetters {
public:
    std::string shiftingLetters(const std::string& s, const std::vector<std::vector<int>>& shifts) {
        std::string a = s;
        for (const std::vector<int>& q : shifts) {
            for (int i = q[0]; i <= q[1]; ++i) {
                if (q[2] == 1) a[i] = a[i] == 'z' ? 'a' : static_cast<char>(a[i] + 1);
                else a[i] = a[i] == 'a' ? 'z' : static_cast<char>(a[i] - 1);
            }
        }
        return a;
    }
};
