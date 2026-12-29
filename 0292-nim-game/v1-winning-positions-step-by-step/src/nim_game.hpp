#pragma once

class NimGame {
public:
    bool canWinNim(int n) {
        bool one = false, two = true, three = true;
        while (n-- > 0) {
            bool wins = !one || !two || !three;
            three = two;
            two = one;
            one = wins;
        }
        return one;
    }
};
