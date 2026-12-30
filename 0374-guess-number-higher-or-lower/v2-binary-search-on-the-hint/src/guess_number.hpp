#pragma once

#include <numeric>

class GuessNumber {
    int pick = 0;

public:
    explicit GuessNumber(int pick) : pick(pick) {}

    /** The game's API: -1 if num is too high, 1 if too low, 0 if correct. */
    int guess(int num) { return (pick > num) - (pick < num); }

    int guessNumber(int n) {
        int lo = 1, hi = n;
        while (true) {
            int mid = std::midpoint(lo, hi);
            int r = guess(mid);
            if (r == 0) return mid;
            if (r < 0) hi = mid - 1;
            else lo = mid + 1;
        }
    }
};
