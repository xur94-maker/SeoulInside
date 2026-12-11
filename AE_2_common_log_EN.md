# AE.2 Common Logarithms: Once More, and Deeper

*AE.2 · Algebra · Exponents and Logarithms · Part 2 (review and extension)*

> **Every positive number can be written as 10^□.**
> Then multiplication becomes adding □, division subtracting, and powers multiplying.

This □ is the **log** you met in Part 1. Here you build and use it yourself, and restate it in log notation in **Step 8**.

You need the `10^x` key (or `x^y`) on a scientific calculator.

---

## Step 1. Why do exponents add?

```
10^2 × 10^3 = (10×10) × (10×10×10) = 10^(2+3) = 10^5
10^5 ÷ 10^2 = 10^(5−2) = 10^3          ← subtract what cancels
(10^2)^3    = 10^2 × 10^2 × 10^2 = 10^(2×3) = 10^6
```

### Deeper: 10^0 and negative exponents

Each step down divides by 10.

```
10^3  = 1000
10^2  = 100     (÷10)
10^1  = 10      (÷10)
10^0  = 1       (÷10)
10^−1 = 0.1     (÷10)
10^−2 = 0.01    (÷10)
```

The subtraction rule agrees: 10^2 ÷ 10^2 = 10^0 = 1

**Practice:** ① 10^1 × 10^3 ② 10^6 ÷ 10^2 ③ (10^4)^2 ④ 100 × 1000

Answers: 10^4, 10^4, 10^8, 10^5

---

## Step 2. What power of 10 lies between 1 and 10?

| Input | Result |
|---|---|
| 10^0.30103 | 2 |
| 10^0.47713 | 3 |
| 10^0.60206 | 4 |
| 10^0.69898 | 5 |
| 10^0.77816 | 6 |
| 10^0.84510 | 7 |
| 10^0.90309 | 8 |
| 10^0.95426 | 9 |

The screen shows values very close to whole numbers, such as 3.00006. The true exponents are endless decimals, so these are approximations. Some last digits are rounded up for readability.

### Deeper: what does a decimal exponent mean?

"Multiply 10 by itself 0.5 times" makes no sense. Instead, find the number that keeps the rule.

```
10^0.5 × 10^0.5 = 10^1 = 10
```

So 10^0.5 = √10 ≈ 3.162. Likewise 10^0.25, whose square is 10^0.5, is about 1.778.

The same holds for 0.30103 ≈ 3/10. Ten copies of 10^0.3 give 1000, and ten copies of 2 give 1024, so 10^0.3 is very close to 2.

---

## Step 3. Find the rules in the table

1. How do the exponents of 4 and 8 relate to that of 2?
2. Add the exponents of 2 and 3. Whose exponent is it?
3. Subtract the exponent of 2 from 1. Whose is it?

.

.

```
4 = 2 × 2     = 10^0.30103 × 10^0.30103 = 10^0.60206
6 = 2 × 3     = 10^0.30103 × 10^0.47713 = 10^0.77816
8 = 2 × 2 × 2 = 10^(0.30103 × 3)        = 10^0.90309
9 = 3 × 3     = 10^(0.47713 × 2)        = 10^0.95426
5 = 10 ÷ 2    = 10^1 ÷ 10^0.30103       = 10^0.69897
```

For 5 the last digit differs from the table (0.69898) because of rounding.

The rules of Step 1 work **for decimal exponents too**. The exponents of 2, 3, and 7 are enough to build 2 through 9.

---

## Step 4. Four moves for any whole number

1. **Split** it into a product of smaller numbers.
2. **Convert** each to 10^□.
3. **Calculate** with the □ values.
4. **Read** the result.

### Examples

```
2 × 4 = 10^0.30103 × 10^0.60206 = 10^0.90309 = 8
12    = 3 × 4 = 10^(0.47713 + 0.60206) = 10^1.07919
35    = 5 × 7 = 10^(0.69898 + 0.84510) = 10^1.54408

12 × 35 = 10^(1.07919 + 1.54408)
        = 10^2.62327
        = 10^2 × 10^0.62327
        ≈ 100 × 4.2 = 420

56 ÷ 8  = 10^(1.74819 − 0.90309) = 10^0.84510 = 7
```

### Practice A

① 3 × 3 ② 6 × 6 ③ 3 × 9 ④ 8 ÷ 4 ⑤ 9 ÷ 3

### Practice B: write as 10^□

⑥ 14 ⑦ 15 ⑧ 24 ⑨ 45 ⑩ 63

### Answers

```
① 10^(0.47713 + 0.47713) = 10^0.95426 = 9
② 10^(0.77816 + 0.77816) = 10^1.55632 = 36
③ 10^(0.47713 + 0.95426) = 10^1.43139 = 27
④ 10^(0.90309 − 0.60206) = 10^0.30103 = 2
⑤ 10^(0.95426 − 0.47713) = 10^0.47713 = 3
⑥ 2×7 → 10^1.14613
⑦ 3×5 → 10^1.17611
⑧ 3×8 → 10^1.38022
⑨ 5×9 → 10^1.65324
⑩ 7×9 → 10^1.79936
```

### Once more: same number, different routes

```
36 = 6 × 6     → 0.77816 + 0.77816 = 1.55632
36 = 4 × 9     → 0.60206 + 0.95426 = 1.55632
36 = 2×2×3×3   → 0.30103×2 + 0.47713×2 = 1.55632
```

### Reading backward

```
Integer part 2        → 10^2 = 100
Decimal part 0.62327  → between 4 (0.60206) and 5 (0.69898)
42 = 6 × 7            → 0.77816 + 0.84510 = 1.62326
So 10^0.62326 = 4.2, and the answer is 420
```

### Practice C

① 10^1.20412 ② 10^1.39796 ③ 10^2.07918 ④ 10^1.32223

Answers: 16, 25, 120, 21

---

## Step 5. Estimating without a calculator

Where do the exponents of 2, 3, and 7 come from? You can estimate them from nearby numbers.

- **2:** 2^10 = 1024 ≈ 10^3, so □ × 10 ≈ 3 and □ ≈ 0.3
- **3:** 3^4 = 81 ≈ 80 = 8 × 10, so □ × 4 ≈ 0.9 + 1 = 1.9 and □ ≈ 0.475
- **7:** 7^2 = 49 ≈ 50 = 100 ÷ 2, so □ × 2 ≈ 2 − 0.3 = 1.7 and □ ≈ 0.85

### Deeper: what about 11 and 13?

Borrow a nearby number.

```
11^2 = 121 ≈ 120 = 3 × 4 × 10
□ × 2 ≈ 0.47713 + 0.60206 + 1 = 2.07919
□ ≈ 1.040   (calculator: 1.04139)

13^2 = 169 ≈ 168 = 3 × 7 × 8
□ × 2 ≈ 0.47713 + 0.84510 + 0.90309 = 2.22532
□ ≈ 1.113   (calculator: 1.11394)
```

### Deeper: where does error come from?

Raising to the 100th power multiplies a small error by 100.

```
100 × 0.30103       = 30.103
100 × 0.3010299957  = 30.10299957
```

This is enough for counting digits, but more leading digits require longer exponents.

---

## Step 6. Large and small numbers

Split □ into **an integer plus a decimal part from 0 up to 1**.

```
10^3.30103  = 10^3  × 10^0.30103 = 1000 × 2 = 2000
10^−1.69897 = 10^−2 × 10^0.30103 = 0.01 × 2 = 0.02
```

| Number | 10^□ |
|---|---|
| 0.02 | 10^(−2 + 0.30103) |
| 0.2 | 10^(−1 + 0.30103) |
| 2 | 10^0.30103 |
| 20 | 10^1.30103 |
| 2000 | 10^3.30103 |

- The decimal part, the **mantissa**, sets the leading digits.
- The integer part, the **characteristic**, sets the size.
- For numbers of 1 or more, **digits in the integer part = characteristic + 1**.

**Practice:** ① 300 = 10^□ ② 7000 = 10^□ ③ 0.05 = 10^□ ④ 10^2.60206 = ? ⑤ 20 × 300

Answers: 2.47713, 3.84510, −2 + 0.69898, 400, 10^3.77816 = 6000

---

## Step 7. Feel the power: huge numbers

```
2^100 = (10^0.30103)^100 = 10^30.103  → 31 digits
```

**Practice:** How many digits are in ① 2^10 ② 3^20 ③ 2^64? ④ At which decimal place does 0.5^10 first become nonzero?

Answers

- ① 10^3.0103 → 4 digits (1024)
- ② 10^9.5426 → 10 digits
- ③ 10^19.26592 → 20 digits
- ④ 10^−3.0103 = 10^(−4 + 0.9897) → 4th place

---

## Step 8. Meeting the common logarithm again

> **If 10^□ = A, then □ = log A**

- log 2 = 0.3010299957…
- log 3 = 0.4771212547…
- log 7 = 0.8450980400…

| What you did | In log notation |
|---|---|
| 6 = 2 × 3, added | log 6 = log 2 + log 3 |
| 5 = 10 ÷ 2, subtracted | log 5 = 1 − log 2 |
| 8 = 2^3, tripled | log 8 = 3 log 2 |
| 200 = 10^2 × 2 | log 200 = 2 + log 2 |

There are no new rules to memorize. You have already done these.

---

## Step 9. Common mistakes

| Wrong | Right |
|---|---|
| log(2+3) = log 2 + log 3 | The right side is log 6; the left is log 5. |
| log 2 × log 3 = log 6 | Add the two to get log 6. |
| log 6 ÷ log 2 = log 3 | log 3 is log 6 **−** log 2. |
| Cancel log to get 6 ÷ 2 | `log` is an instruction, not a factor. |

**Check:** ① log 180 ② log 2.5 ③ log 5000 ④ log 0.003

Answers

- ① log 2 + log 9 + 1 = 2.25529
- ② 1 − log 4 = 0.39794
- ③ log 5 + 3 = 3.69898
- ④ log 3 − 3 = −2.52287

---

## Step 10. Why 10, and what comes next

### The slide rule: adding lengths multiplies

Mark 2 at a length of 0.301 from 1, and 3 at 0.477. Joined end to end they reach 0.778, the mark for 6.

### Bases and history

We count in tens, so with base 10 the integer part directly gives the size.

Napier published logarithms in 1614. Briggs developed the base-10 form and in 1617 published a table for 1 to 1000. People used such tables to turn large multiplications into additions.

Other bases work too: 2^3 = 8 is log₂ 8 = 3. The base-e logarithm is the natural logarithm (`ln`).

---

**In one line:** write numbers as 10^□, calculate with the □, and read the number back. That □ is the log.
