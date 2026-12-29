#include "../src/kth_symbol_in_grammar.hpp"

#include <iterator>
#include <string>

#include "check.hpp"

static KthSymbolInGrammar solution;

static void symbol(int n, int k, int expected) { expectEqual(expected, solution.kthGrammar(n, k)); }

TEST(symbolTable) {
    symbol(1, 1, 0);
    symbol(2, 1, 0);
    symbol(2, 2, 1);
    symbol(3, 3, 1);
    symbol(3, 4, 0);
    symbol(4, 5, 1);
    symbol(30, 434991989, 0);
}

TEST(matchesBuiltRows) {
    std::string row = std::string("0");
    for (int n = 1; n <= 10; ++n) {
        for (int k = 1; k <= std::ssize(row); ++k) expectEqual(row[k - 1] - '0', solution.kthGrammar(n, k));
        std::string next;
        for (char c : row) next += c == '0' ? std::string("01") : "10";
        row = next;
    }
}
