#pragma once

#include <bit>

class KthSymbolInGrammar {
public:
    int kthGrammar(int /* n */, int k) { return std::popcount(static_cast<unsigned>(k - 1)) & 1; }
};
