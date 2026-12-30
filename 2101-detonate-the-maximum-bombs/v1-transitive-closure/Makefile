# make           builds and runs the tests
# make sanitize  the same with the address and undefined behaviour sanitizers
# make clean     removes build/
CXX ?= c++
CXXFLAGS ?= -O2
override CXXFLAGS += -std=c++20 -Wall -Wextra -Wno-char-subscripts
BUILD ?= build

HEADERS := $(wildcard src/*.hpp tests/*.hpp)
TESTS := $(patsubst tests/%.cpp,$(BUILD)/%,$(sort $(wildcard tests/*_test.cpp)))

.PHONY: test sanitize clean

test: $(TESTS)
	@for t in $(TESTS); do echo "$$(basename $$t):"; ./$$t || exit 1; done

$(BUILD)/%: tests/%.cpp $(HEADERS)
	@mkdir -p $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

sanitize:
	@$(MAKE) test BUILD=build/sanitize CXXFLAGS="-O1 -g -fsanitize=address,undefined -fno-sanitize-recover=undefined"

clean:
	rm -rf build
