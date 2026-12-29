#pragma once

class ComplementOfBase10 {
public:
    int bitwiseComplement(int n) {
        int out = 0, place = 1;
        do {
            if (n % 2 == 0) out += place;
            n /= 2;
            place *= 2;
        } while (n > 0);
        return out;
    }
};
