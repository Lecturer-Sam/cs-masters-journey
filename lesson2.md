### Lesson 1 Assessment: **Passed with Distinction!**
Your answers are spot-on:
* **A1:** Exact right—$0.4$ and $0.6$ are the **weights** ($w_1, w_2$). *(Tiny notation tip: in ML, $x$ = input, $w$ = weight, and $y$ = output/prediction, so $y = w_1x_1 + w_2x_2$.)*
* **A2:** Great intuition! In physics, vectors have magnitude and direction; in Data Science, a vector is an **ordered list of numbers** (e.g., `[78, 80, 86]` represents a point in 3D space).
* **A3:** 100% correct.
* **B1 & B2:** Clean, readable Python. Checking `if len(scores) == 0:` to prevent division by zero is **great defensive programming**—a habit interviewers love.

I have created `cs_mentor_progress.md` in your workspace to track your journey, and **Lesson 1 is now marked complete**.

---

# Module 1, Lesson 2: Data Structures (Lists & Dictionaries), Loops, and the Math of Spread

## 1. Concept Explained Simply (Teacher-Friendly Approach)
Imagine you are managing **Class 5B** with 40 pupils.
* A **List** (`[...]`) is like a **class register** ordered by position: `scores = [78, 85, 62, 90]`. You look things up by index (`scores[0]` is the first pupil).
* A **Dictionary** (`{...}`) is like a **labelled filing cabinet** or **student ID card**: `{"Kwame": 78, "Ama": 85, "Kofi": 62}`. You look things up by **key** (the pupil's name) to get the **value** (their score).
* A **Loop** (`for`) is how you tell Python: *"Go through every single pupil in the register, one by one, and do the same task."*

---

## 2. The Mathematics Behind the Technology
In Lesson 1, we learned the **Mean** ($\bar{x}$). But in education—and in AI—the mean alone can lie!

Suppose **Class A** has scores `[50, 50, 50, 50]` (Mean = **50**) and **Class B** has scores `[10, 20, 80, 90]` (Mean = **50**). Both classes have the exact same average, yet **Class B** is wildly spread out!

To measure how spread out data is, Data Scientists use **Variance ($\sigma^2$)** and **Standard Deviation ($\sigma$)**:
1. **Variance ($\sigma^2$):** The average of the *squared* differences from the mean:
   $$\sigma^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - \bar{x})^2$$
   *(We square the differences so negative and positive differences don't cancel each other out.)*
2. **Standard Deviation ($\sigma$):** The square root of the variance, bringing the unit back to normal score points:
   $$\sigma = \sqrt{\sigma^2}$$

*Why it matters in AI:* Before feeding data into Machine Learning models (like Neural Networks or K-Means Clustering), we **standardize** features using the mean and standard deviation: $z = \frac{x - \bar{x}}{\sigma}$.

---

## 3. Practical Python Example (Ghanaian Classroom Context)
Let's combine a **Dictionary**, a **for-loop**, and **Standard Deviation** to analyze a small class.

```python
import math

class_scores = {
    "Kwame": 78,
    "Ama": 85,
    "Kofi": 62,
    "Abena": 90,
    "Yaw": 55
}

# 1. Extract all scores into a list
scores = list(class_scores.values())

# 2. Compute the Mean
mean = sum(scores) / len(scores)

# 3. Compute Variance using a loop
squared_diffs = []
for score in scores:
    diff = score - mean
    squared_diffs.append(diff ** 2)

variance = sum(squared_diffs) / len(scores)
std_dev = math.sqrt(variance)

print(f"Class Mean: {mean:.2f}")
print(f"Variance: {variance:.2f}")
print(f"Standard Deviation: {std_dev:.2f}")
```

---

## 4. Certification & Interview Prep
* **Master's / Industry Interview Question:**
  > *"When would you choose a Dictionary over a List in Python, and why do we square the differences when calculating Variance?"*
  * **How to answer:** Use a **List** when order matters or you need to iterate sequentially; use a **Dictionary** when you need fast lookups by a unique key (like a student ID or name). We square differences in variance so positive and negative deviations don't cancel out, and to penalize larger outliers more heavily.

---

## 5. End-of-Lesson Checklist (Your Action Items)

### A. Quick Quiz (Reply with your answers!)
1. In `class_scores = {"Kwame": 78, "Ama": 85}`, what is `"Kwame"` called, and what is `78` called?
2. If all pupils in a class score the **exact same mark** (e.g., `[70, 70, 70, 70]`), what is the **Standard Deviation**?
3. Why do we take the square root of Variance to get Standard Deviation?

### B. Practical Tasks
1. Write a function `find_top_student(student_dict)` that takes a dictionary of `{name: score}` and returns the **name and score** of the highest-scoring pupil using a `for` loop.
2. Write a function `count_pass_fail(student_dict, pass_mark=50)` that returns how many pupils passed and how many failed.

### C. GitHub Project Task
1. Add these new functions (`find_top_student`, `count_pass_fail`, and your standard deviation calculation) to your `module-01-foundations/sba_calculator.py` file and push the update to GitHub with a clear commit message (e.g., `Add class statistics and top student analyzer`).

### D. What to Study Next
* **Lesson 3:** *Git, GitHub, & Version Control Workflow* (branching, commits, pull requests) + *List Comprehensions* in Python.

---

**Your turn!** Reply with your answers to the **3 Quiz questions** and your **2 Python functions** when you're ready.