# Reflection

Name: Suvijuk Samitimata

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My first tests caught 3 of 11 bugs, because they had only one easy, positive input per method. At the end they caught all 11 of 11.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> I missed bug08 because I only checked what `divide` returned, not whether it changed the number it was called on. I added `test_divide_leaves_operands_unchanged`, which checks that `x` and `y` keep their values after `x.divide(y)`.
