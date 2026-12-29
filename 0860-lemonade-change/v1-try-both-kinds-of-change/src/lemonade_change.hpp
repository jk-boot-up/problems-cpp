#pragma once

#include <iterator>
#include <vector>

class LemonadeChange {
public:
    bool lemonadeChange(const std::vector<int>& bills) { return serve(bills, 0, 0, 0); }

private:
    bool serve(const std::vector<int>& bills, int i, int fives, int tens) {
        if (fives < 0 || tens < 0) return false;
        if (i == std::ssize(bills)) return true;
        if (bills[i] == 5) return serve(bills, i + 1, fives + 1, tens);
        if (bills[i] == 10) return serve(bills, i + 1, fives - 1, tens + 1);
        return serve(bills, i + 1, fives - 1, tens - 1) || serve(bills, i + 1, fives - 3, tens);
    }
};
