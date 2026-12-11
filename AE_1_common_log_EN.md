# AE.1 Common Logarithms: Press First, Understand Later

*AE.1 · Algebra · Exponents and Logarithms · Part 1*

---

## 0. What you need

- A calculator (turn a smartphone calculator sideways to get the scientific one)
- A power key: `10^x`, `x^y`, or `^`
- The basic idea of an exponent: 10² = 10 × 10 = 100

Two keys look similar:

- `log`: the common logarithm, base 10. This is our subject.
- `ln`: the natural logarithm, base e. We do not use it here.

Mixing them up gives completely different results.

---

## Step 1. Start with whole-number exponents

- 10^0 = 1
- 10^1 = 10
- 10^2 = 100
- 10^3 = 1000
- 10^4 = 10000

Each time the exponent goes up by 1, the number becomes 10 times larger.

> What power of 10 gives a number between 1 and 10, such as 2, 3, or 5?

The exponent should lie between 0 and 1. Check it in the next step.

---

## Step 2. Try decimal exponents

Type both lists into your calculator. No reasons yet, just results.

### 2-1. Five decimal places

- 10^0.30103 = 2
- 10^0.47713 = 3
- 10^0.60206 = 4
- 10^0.69898 = 5
- 10^0.77816 = 6
- 10^0.84510 = 7
- 10^0.90309 = 8
- 10^0.95426 = 9

### 2-2. Ten decimal places

- 10^0.3010299957 = 2
- 10^0.4771212548 = 3
- 10^0.6020599914 = 4
- 10^0.6989700044 = 5
- 10^0.7781512505 = 6
- 10^0.8450980401 = 7
- 10^0.9030899871 = 8
- 10^0.9542425096 = 9

A decimal exponent between 0 and 1 gives a number between 1 and 10.

### 2-3. Reading the screen

You will see values very close to whole numbers:

- 10^0.30103 → 2.00000002
- 10^0.47713 → 3.00006
- 10^0.69898 → 5.00012
- 10^0.84510 → 7.00003

With ten places they get much closer:

- 10^0.3010299957 → 2.00000000017
- 10^0.4771212548 → 3.00000000055

The calculator is not wrong. The true exponents are endless decimals, and we cut them to 5 or 10 places. For now, just remember that they are approximations.

**Why some last digits are rounded up.** Ordinary rounding puts some results just below the whole number. With 0.47712, 3 shows as 2.99999. A value such as 3.00006 is easier for beginners, so the last digit was rounded up.

**The equations still work.** For 4, 6, 8, and 9, adding or multiplying the rounded-up values matches exactly. Only 5 differs: 1 − 0.30103 = 0.69897, which gives 4.99999995, so it is written as 0.69898.

Step 3 uses the five-place values.

---

## Step 3. Find the pattern: exponents for 2 through 9

One shorthand: the "how many" in "10 to what power gives 2", namely 0.30103, will be written **log 2**. Likewise log 3 and log 7. Treat it as a name tag for now. Step 9 explains it.

### 3-1. Stop and look

**Question 1.** What do you notice about 0.30103, 0.60206, and 0.90309?

**Question 2.** How are 0.47713 and 0.95426 related?

**Question 3.** What is 0.30103 + 0.47713? Where is it in the list?

**Question 4.** What is 1 − 0.30103? Where is it? (The last digit differs by 1. Recall 2-3.)

**Question 5.** Can 0.84510, the exponent for 7, be built from the others?

Try on paper before reading on. Even an unsuccessful attempt helps.

.

.

.

### 3-2. Hints

- 4 and 8 come from 2: 2 × 2 = 4, 2 × 2 × 2 = 8.
- 9 comes from 3: 3 × 3 = 9.
- 6 comes from 2 and 3: 2 × 3 = 6.
- 5 comes from 10 and 2: 10 ÷ 2 = 5.

### 3-3. Answers, one by one

#### 2 → exponent 0.30103
- A starting value checked on the calculator.

#### 3 → exponent 0.47713
- A starting value checked on the calculator.

#### 4 → exponent 0.60206
- 4 = 2 × 2, so add the exponent twice.
- 0.30103 × 2 = 0.60206
- Surprising but true: log 4 is exactly twice log 2.

#### 5 → exponent 0.69898
- 5 = 10 ÷ 2. Division becomes subtraction.
- 1 − 0.30103 = 0.69897
- The exponent of 10 is 1, so subtract from 1. The last digit is raised to 0.69898 (see 2-3).

#### 6 → exponent 0.77816
- 6 = 2 × 3. Multiplication becomes addition.
- 0.30103 + 0.47713 = 0.77816

#### 7 → exponent 0.84510
- 7 is prime and cannot be split into 2, 3, or 5, so it is a starting value.
- (3-8 shows how to build it without a calculator.)

#### 8 → exponent 0.90309
- 8 = 2 × 2 × 2
- 0.30103 × 3 = 0.90309

#### 9 → exponent 0.95426
- 9 = 3 × 3
- 0.47713 × 2 = 0.95426

### 3-4. The list again, with reasons

- 10^0.30103 = 2 ← starting value
- 10^0.47713 = 3 ← starting value
- 10^0.60206 = 4 ← 0.30103 × 2
- 10^0.69898 = 5 ← 1 − 0.30103, rounded up
- 10^0.77816 = 6 ← 0.30103 + 0.47713
- 10^0.84510 = 7 ← starting value
- 10^0.90309 = 8 ← 0.30103 × 3
- 10^0.95426 = 9 ← 0.47713 × 2

At the two ends: 10^0 = 1 and 10^1 = 10.

### 3-5. Three rules

- Multiplication becomes **addition** of exponents.
- Division becomes **subtraction**.
- Powers become **multiplication**.

> Working with exponents makes each calculation one level easier.

This is why the method was invented about 400 years ago (Step 8).

### 3-6. Predict before you press

- **A.** 10^(0.30103 + 0.47713)
- **B.** 10^(1 − 0.30103)
- **C.** 10^(0.30103 × 3)
- **D.** 10^(0.47713 × 2)
- **E.** 10^(0.30103 + 0.84510) (Hint: 2 × 7)

Answers: A → 6, B → 5 (4.99999995 reads as 5), C → 8, D → 9, E → 14

### 3-7. Bonus: numbers not on the list

- 12 = 3 × 4 → 1.07919
- 14 = 2 × 7 → 1.14613
- 15 = 3 × 5 → 1.17611
- 16 = 2⁴ → 1.20412
- 18 = 2 × 9 → 1.25529
- 21 = 3 × 7 → 1.32223
- 25 = 5 × 5 → 1.39796

With log 2, 3, 5, and 7 you can build the log of any number whose prime factors are only these.

### 3-8. Where the starting values come from

#### log 2 from 2^10 = 1024
- 1024 is close to 1000 = 10^3, so 10 × log 2 ≈ 3.
- log 2 ≈ 0.3 (actual 0.30103…)

#### log 7 from 7² = 49
- 49 is close to 50 = 100 ÷ 2, whose exponent is 2 − 0.3 = 1.7.
- log 7 ≈ 1.7 ÷ 2 = 0.85 (actual 0.84510…)

#### log 3 from 3⁴ = 81
- 81 is close to 80 = 8 × 10, whose exponent is 0.9 + 1 = 1.9.
- log 3 ≈ 1.9 ÷ 4 = 0.475 (actual 0.47712…)

All three are close to about two decimal places. The key skill is to find a nearby number and compare exponents.

---

## Step 4. Large numbers: characteristic and mantissa

```
10^2.30103 = 10^2 × 10^0.30103 = 100 × 2 = 200
10^3.47713 = 10^3 × 10^0.47713 = 1000 × 3 = 3000
```

### Same decimal part, same digits

- 10^0.30103 = 2
- 10^1.30103 = 20
- 10^2.30103 = 200
- 10^3.30103 = 2000
- 10^4.30103 = 20000

### Two roles

- The integer part is the **characteristic**. It sets the size.
- The decimal part is the **mantissa**. It sets the leading digits.

### Counting digits

> Number of digits = characteristic + 1 (for numbers of 1 or more, counting the integer part)

- log 2 = 0.30103 → 1 digit
- log 20 = 1.30103 → 2 digits
- log 2000 = 3.30103 → 4 digits

---

## Step 5. Negative exponents: numbers below 1

```
10^-1.69897 = 10^-2 × 10^0.30103 = 0.01 × 2 = 0.02
```

Keep **the decimal part 0 or positive**: −1.69897 = −2 + 0.30103

- −0.69897 = −1 + 0.30103 → 0.2
- −1.69897 = −2 + 0.30103 → 0.02
- −2.69897 = −3 + 0.30103 → 0.002
- −3.69897 = −4 + 0.30103 → 0.0002

The leading digit stays 2; only the number of zeros changes.

---

## Step 6. Practice

Use log 2 = 0.30103, log 3 = 0.47713, log 5 = 0.69898, log 7 = 0.84510.

1. log 5000
2. log 0.003
3. log 180 (180 = 2 × 9 × 10)
4. log 2.5 (2.5 = 10 ÷ 4)
5. How many digits does 2^10 have?
6. How many digits does 2^100 have?
7. How many digits does 3^20 have?
8. In 0.5^10, at which decimal place does the first nonzero digit appear?

.

.

.

### Answers

1. 3 + 0.69898 = **3.69898**
2. −3 + 0.47713 = **−2.52287**
3. 0.30103 + 0.95426 + 1 = **2.25529**
4. 1 − 0.60206 = **0.39794**
5. 3.0103 → **4 digits** (1024)
6. 30.103 → **31 digits**
7. 9.5426 → **10 digits** (3486784401)
8. −3.0103 = −4 + 0.9897 → **4th place** (0.0009765625)

---

## Step 7. Common mistakes

### 1. "log(2 + 3) = log 2 + log 3"
- log 2 + log 3 = 0.77816 = **log 6**, but log(2 + 3) = log 5 = 0.69898.

### 2. "log 2 × log 3 = log 6"
- The product is 0.14363. To get log 6 you must **add**.

### 3. "log 6 ÷ log 2 = log 3"
- The quotient is 2.585. To get log 3 you must **subtract**: log 6 − log 2.

### 4. "log can be cancelled"
`log` is not a factor in front of a number. It asks "10 to what power?"

### A safety check
If a formula looks doubtful, test it with 2, 3, or 5. One counterexample proves it false.

---

## Step 8. Why 10?

### Reason 1. The decimal system
10, 100, 1000 have exponents 1, 2, 3, so the integer part of a log connects directly to the number of digits.

### Reason 2. Old calculating tools

- John Napier published logarithms in 1614.
- Henry Briggs visited Napier and proposed base 10, leading to today's common logarithm.
- Briggs's 1617 table gave logs of 1 to 1000 to 14 places.
- Tables turned multiplication into addition: look up the logs, add, and look up the number for the sum.
- Tables usually listed **only the mantissa**; users found the characteristic by counting digits.
- The slide rule uses the same idea: adding the distances for 2 and 3 reads 6. It was a basic engineering tool until electronic calculators arrived in the 1970s.

The list in Step 2 matches the very beginning of such a table.

---

## Step 9. Naming it: this exponent is the common logarithm

### 9-1. Press it the other way

- log 2 → 0.3010299957
- log 3 → 0.4771212547
- log 5 → 0.6989700043
- log 7 → 0.8450980400

`10^x` takes an exponent and gives a number; `log` takes a number and gives the exponent.

The calculator rounds normally, so the last digit may differ by 1 from list 2-2, for the reason in 2-3.

### 9-2. The name

> log A = the answer to "10 to what power gives A?"

A logarithm is not a new kind of calculation. It is a name for an exponent. The decimal values are approximations.

- log 1 = 0
- log 10 = 1
- log 100 = 2
- log 1000 = 3
- log 10000 = 4

---

## Step 10. Next: other bases

- Other bases work the same way: 2³ = 8 is written log₂ 8 = 3.
- Base e gives the natural logarithm, the `ln` key.
- The rules stay: multiplication to addition, division to subtraction, powers to multiplication.
