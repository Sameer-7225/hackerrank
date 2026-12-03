# Complexity Analysis

`N` denotes the problem's primary input size; `Q` denotes the number of
queries where applicable. Space refers to algorithmic auxiliary storage
unless otherwise noted.

| Problem | Time Complexity | Space Complexity |
|---|---:|---:|
| Diagonal Difference | O(N) | O(1) |
| Dynamic Array | O(N + Q) | O(N + Q) |
| Time Conversion | O(1) | O(1) |
| Compare the Triplets | O(1) | O(1) |
| Sparse Arrays | O(N + Q) expected | O(N) |

## Why these bounds apply

### Diagonal Difference

The algorithm adds one element from each diagonal for every matrix row, so
the number of operations grows linearly with the matrix dimension `N`. It
stores only two running sums, requiring O(1) auxiliary space. The matrix
itself is input storage.

### Dynamic Array

Creating the `N` sequence containers costs O(N), and processing each of the
`Q` queries takes amortized O(1), giving O(N + Q) time. There are `N`
containers and at most `Q` values can be appended, so stored sequence data
uses O(N + Q) space in the worst case; collected query answers can also number
up to `Q`. The O(N) space shorthand applies when `N` is used to mean the total
number of stored elements rather than only the initial sequence count.

### Time Conversion

The input format has a fixed number of characters. Reading the hour, checking
the suffix, and forming the output each take constant work and space.

### Compare the Triplets

There are always exactly three rating pairs, so the comparisons and two score
counters take constant time and auxiliary space.

### Sparse Arrays

The algorithm visits each of the `N` strings once to build frequencies and
each of the `Q` queries once to retrieve a count. Hash table insertion and
lookup are expected O(1), resulting in expected O(N + Q) time. The dictionary
stores one entry per distinct input string, which is at most `N`.
