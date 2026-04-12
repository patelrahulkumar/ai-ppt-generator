# TaskPY200_T6: Find the Smallest Number With Digit Constraints

## Description

This Python program finds the **smallest number** within a given range that satisfies specific digit-based conditions.

---

## Problem Statement

Given an integer **N**, check numbers from **1 to N** and find the **smallest number** that:

* Does NOT contain digit `0`
* Contains exactly **two `3`s**
* Has a digit sum divisible by **7**

If no such number exists, return:

```
-1
```

---

## How It Works

1. Loop from `1` to `N`
2. Convert number to string for digit checks
3. Apply conditions:

   * Skip if `'0'` is present
   * Skip if count of `'3'` ≠ 2
   * Skip if digit sum % 7 ≠ 0
4. Print the first valid number and stop

---

## Example

### Input:

```
Enter N: 500
```

### Output:

```
133
```

### Explanation:

* No `0` ✔
* Two `3`s ✔
* Digit sum = 1 + 3 + 3 = 7 ✔

---

## Concepts Used

* For loop
* String conversion
* `.count()` function
* Conditional statements (`if`, `continue`, `break`)
* Digit sum calculation
* Modulus operator `%`

---

## Time Complexity

```
O(N × d)
```

Where `d` = number of digits.

---

## Purpose

Good practice for:

* Logical filtering
* Digit manipulation
* Loop optimization

---

## License

Free for learning and educational use.
