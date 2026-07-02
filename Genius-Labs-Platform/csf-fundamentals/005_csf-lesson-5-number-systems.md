# Lesson 5: Number Systems

How computers represent numbers — decimal, binary, and why it matters.

- **Difficulty:** beginner
- **Estimated time:** 30 min
- **Labs lesson id:** `csf-lesson-5-number-systems`

---

## Why Number Systems?

Computers don't understand letters, words, or pictures directly. Underneath everything — every photo, every song, every chat message — it's all **numbers**. And the only number system computers natively understand is **binary**.

Understanding number systems lets you peek under the hood of how every piece of software actually works.

## Decimal: the system you grew up with

The **decimal** system has **10 digits**: `0, 1, 2, 3, 4, 5, 6, 7, 8, 9`. It's called "base 10."

When you write `347`, you're really saying:
- **3** hundreds (3 × 100)
- **4** tens (4 × 10)
- **7** ones (7 × 1)

Each position is a power of 10. That's why it's base 10.

```
Position:  hundreds  tens  ones
Value:      100      10    1
Digit:       3        4    7
```

## Binary: how computers count

The **binary** system has only **2 digits**: `0` and `1`. It's "base 2."

When you write `101` in binary, you're saying:
- **1** four (1 × 4)
- **0** twos (0 × 2)
- **1** one (1 × 1)

That equals **5** in decimal.

```
Position:  fours  twos  ones
Value:       4     2    1
Digit:       1     0    1
Total:       4 + 0 + 1 = 5
```

## Why binary?

Computer hardware is built from billions of tiny switches. A switch has two states: **off** (0) and **on** (1). That's the whole story — binary is the natural language of electronic hardware.

Everything else (decimal numbers you see on screen, letters, images) is *translated* from binary by software.

## A quick reference

| Decimal | Binary |
|---|---|
| 0 | 0 |
| 1 | 1 |
| 2 | 10 |
| 3 | 11 |
| 4 | 100 |
| 5 | 101 |
| 8 | 1000 |
| 10 | 1010 |
| 16 | 10000 |

## The mindset shift

You don't need to do binary arithmetic in your head to be a great programmer. But knowing it exists — and knowing that *everything in a computer is binary underneath* — helps a lot when you debug, when you read about memory, or when you eventually care about performance.

## What this lesson gives you

By the end of this lesson, you should be able to:
- Explain the difference between decimal (base 10) and binary (base 2)
- Convert a small binary number to decimal
- Explain *why* computers use binary rather than decimal

## Knowledge check

1. Which number system do computers natively use under the hood?
   - [ ] Decimal (base 10)
   - [x] Binary (base 2)
   - [ ] Hexadecimal (base 16)
   - [ ] Octal (base 8)
   > Computer hardware is built from switches that are either off (0) or on (1) — binary is the natural fit.

2. How many digits does the binary system use?
   - [ ] 1
   - [x] 2
   - [ ] 8
   - [ ] 10
   > Binary uses exactly two digits: 0 and 1.

3. What is the binary number 101 in decimal?
   - [ ] 3
   - [x] 5
   - [ ] 7
   - [ ] 101
   > 101 in binary = (1 × 4) + (0 × 2) + (1 × 1) = 5 in decimal.

4. In the decimal number 347, what does the digit "3" actually represent?
   - [ ] 3 ones
   - [ ] 3 tens
   - [x] 3 hundreds
   - [ ] 3 thousands
   > Each position in decimal is a power of 10. The third position from the right is hundreds, so the 3 means 3 × 100.

5. Why do computers use binary rather than decimal?
   - [ ] Decimal is illegal
   - [x] Computer hardware is built from switches with two states (off/on), which map naturally to 0 and 1
   - [ ] Binary is faster to type
   - [ ] There is no real reason — it's just tradition
   > Binary matches the physical reality of how computer hardware works — switches that are either off or on.

