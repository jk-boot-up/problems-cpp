#pragma once

class ValidPerfectSquare {
public:
    bool isPerfectSquare(int num) {
        for (int odd = 1; num > 0; odd += 2) num -= odd;
        return num == 0;
    }
};
