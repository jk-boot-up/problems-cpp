#pragma once

class GuessNumber {
    int pick = 0;

public:
    explicit GuessNumber(int pick) : pick(pick) {}

private:
    int guess(int num) { return (pick > num) - (pick < num); }

public:
    int guessNumber(int n) {
        int low = 1, high = n;
        while (true) {
            int third = (high - low) / 3, a = low + third, b = high - third;
            int first = guess(a), second = guess(b);
            if (first == 0) return a;
            if (second == 0) return b;
            if (first < 0) high = a - 1;
            else if (second > 0) low = b + 1;
            else {
                low = a + 1;
                high = b - 1;
            }
        }
    }
};
