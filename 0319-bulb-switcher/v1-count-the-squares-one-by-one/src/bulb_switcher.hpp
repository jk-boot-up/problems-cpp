#pragma once

class BulbSwitcher {
public:
    int bulbSwitch(int n) {
        int count = 0;
        for (long long square = 1; square <= n; square += 2LL * count + 1) ++count;
        return count;
    }
};
