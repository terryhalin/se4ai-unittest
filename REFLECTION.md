# Reflection

Name: Htet Aung Lin

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My first bug hunt caught 0 of 11 bugs, because I only had the starter test_add with easy positive fractions. At the end my tests caught all 11 of 11.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> My first tests missed bug03, a negative fraction that can be reduced. I tested negative numbers and reducing separately in my head but never an input that is both at the same time, so I added test_negative_fraction_is_reduced, which checks that Rational(-2, 4) is stored as -1/2.
