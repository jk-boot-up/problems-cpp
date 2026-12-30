# How to run: 116. Populating Next Right Pointers in Each Node

**Version:** v2, Use the level above

This folder is a complete project of its own. Follow the steps from top to bottom; steps 5 to 8 are optional.

## Step 1: Check the tools

You need a C++ compiler with C++20 support (GCC 11, Clang 14 or newer) and `make`. Nothing else has to be installed.

* **macOS:** `xcode-select --install`
* **Ubuntu / Debian:** `sudo apt install g++ make`
* **Windows:** run `wsl --install` once, open Ubuntu, and continue there as on Ubuntu.

Check that both are available:

```bash
c++ --version
make --version
```

## Step 2: Open the project folder

Get the collection once, if you do not have it yet:

```bash
git clone https://github.com/jk-boot-up/problems-cpp.git
cd problems-cpp
```

From the main folder of the collection, go to this project:

```bash
cd 0116-populating-next-right-pointers-in-each-node
cd v2-use-the-level-above
```

## Step 3: Build and run the tests

```bash
make
```

The first run shows the compiler commands. After them, you should see:

```text
populating_next_right_perfect_test:
  PASSED  perfectTree
1 of 1 tests passed
```

## Step 4: Watch the animation

Open `animation/index.html` in a browser, by double click or with one of these commands:

```bash
open animation/index.html        # macOS
xdg-open animation/index.html    # Linux
explorer.exe animation           # Windows (WSL): opens the folder
```

Choose the **Walkthrough** tab, pick the scenario and press **Play**. It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off.

## Step 5: Try your own input

Open `tests/populating_next_right_perfect_test.cpp`, add a test with a new name and your own values, and run `make` again.

The first test of the file shows how it is done:

```cpp
TEST(perfectTree) {
    std::vector<PopulatingNextRightPerfect::Node*> n(8);
    for (int i = 7; i >= 1; --i)
        n[i] = new PopulatingNextRightPerfect::Node(i, 2 * i < 8 ? n[2 * i] : nullptr,
                                                    2 * i + 1 < 8 ? n[2 * i + 1] : nullptr);
    solution.connect(n[1]);
    expectTrue(n[1]->next == nullptr);
    expectTrue(n[3] == n[2]->next);
    expectTrue(n[5] == n[4]->next);
    expectTrue(n[6] == n[5]->next);
    expectTrue(n[7] == n[6]->next);
    expectTrue(n[7]->next == nullptr);
    for (PopulatingNextRightPerfect::Node* node : n) delete node;
}
```

## Step 6: Look for memory errors

This runs the same tests with the address and undefined behaviour sanitizers:

```bash
make sanitize
```

On Linux, this also reports memory that is never freed. On macOS, the sanitizers do not check for that.

## Step 7: Build in another way

With CMake 3.20 or newer (`brew install cmake` or `sudo apt install cmake`):

```bash
cmake -B build
cmake --build build
ctest --test-dir build --output-on-failure
```

Or with the compiler alone:

```bash
mkdir -p build
c++ -std=c++20 -O2 tests/populating_next_right_perfect_test.cpp \
    -o build/populating_next_right_perfect_test
./build/populating_next_right_perfect_test
```

## Step 8: Clean up

This removes the `build` folder:

```bash
make clean
```

## If something does not work

* **`c++: command not found` or `make: command not found`:** install the tools from step 1 and open a new terminal.
* **An error about `-std=c++20`, or `std::ssize` is unknown:** the compiler is too old. Name a newer one, for example `make clean` and then `make CXX=g++-13`.
* **`No rule to make target` or `No targets specified`:** the terminal is in the wrong folder. Go back to step 2.
* **A test says `FAILED`:** the line above it shows the file, the line, the expected and the actual value.
