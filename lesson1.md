Perfect! With **10–15 hours/week**, a **Beginner-to-Intermediate** starting point, and a primary focus on **AI & Data Science** (while keeping your core CS, Software Engineering, Cloud, and Cybersecurity foundations solid), we are on a **5–6 month steady track** to Master's readiness.

Let's begin **Module 1, Lesson 1**.

---

# Module 1, Lesson 1: Computational Thinking, Functions, and the Math of Data

## 1. Concept Explained Simply (Teacher-Friendly Approach)
Think about how you prepare an end-of-term **School-Based Assessment (SBA)** report for an Upper Primary class in Ghana. You don't just stare at 40 pupils' raw scores—you follow a repeatable recipe:
1. Collect the scores (Input).
2. Calculate each pupil's total and average (Process).
3. Assign a grade or remark like *Proficiency* or *Approaching Proficiency* (Decision/Logic).
4. Print the report (Output).

In Computer Science, a **function** is that exact repeatable recipe. Instead of writing the same grading steps 40 times, you write the recipe **once**, give it a name (e.g., `calculate_grade`), and reuse it for any pupil or any class.

---

## 2. The Mathematics Behind the Technology
In **AI and Data Science**, data is rarely a single number—it is a **list of numbers**, which mathematicians call a **Vector**.

Suppose a pupil, Kwame, has scores in 4 subjects:
$$\text{Kwame} = [78, 85, 62, 90]$$
*(English, Mathematics, Science, Computing)*

Two fundamental mathematical operations we use in Data Science every day are:
1. **The Arithmetic Mean (Average):**
   $$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i = \frac{78 + 85 + 62 + 90}{4} = 78.75$$
   *Why it matters in AI:* Machine Learning models constantly compute averages (like **Mean Squared Error**) to measure how far off their predictions are from the truth.

2. **Weighted Average (Dot Product):**
   In the **NaCCA / GES** curriculum, Class Assessment (SBA) might carry **40%** ($0.4$) and End-of-Term Exam **60%** ($0.6$).
   If Kwame scores $80$ in SBA and $70$ in Exam:
   $$\text{Final Score} = (80 \times 0.4) + (70 \times 0.6) = 32 + 42 = 74$$
   *Why it matters in AI:* This exact operation—multiplying inputs by weights and adding them up—is the **core equation of a neuron in a Neural Network** ($y = w_1x_1 + w_2x_2 + b$).

---

## 3. Practical Python Example (Ghanaian Classroom Context)
Let's translate this into clean, reusable Python functions.

```python
def calculate_weighted_score(sba_score, exam_score, sba_weight=0.4, exam_weight=0.6):
    """
    Computes a pupil's final score using GES-style weighting.
    """
    return (sba_score * sba_weight) + (exam_score * exam_weight)

def assign_grade(final_score):
    """
    Assigns a simple proficiency remark based on the final score.
    """
    if final_score >= 80:
        return "High Proficiency (A)"
    elif final_score >= 65:
        return "Proficiency (B)"
    elif final_score >= 50:
        return "Approaching Proficiency (C)"
    else:
        return "Needs Support (D)"

# Example: Kwame's Computing scores
kwame_final = calculate_weighted_score(80, 70)
kwame_grade = assign_grade(kwame_final)

print(f"Kwame's Final Score: {kwame_final:.2f} -> {kwame_grade}")
```

---

## 4. Mini-Project & Portfolio Connection
* **Mini-Project (This Week):** Build a **Class SBA & Exam Analyzer** in Python that takes a dictionary of 5–10 pupils' scores, computes their weighted scores, assigns grades, and finds the **class average** and **highest/lowest scorer**.
* **Portfolio Connection:** Later in Phase 3, we will upgrade this exact concept into an **AI-powered Student Performance Early-Warning System** (predicting which pupils need extra support before BECE) and deploy it on the cloud.

---

## 5. Certification & Interview Prep
* **Recommended Certification (Start Thinking About):**
  * *IBM Data Science Professional Certificate* (Coursera) or *Google Data Analytics* — great for structured foundations, and *AWS Certified Cloud Practitioner* later for Cloud.
* **Master's / Industry Interview Question:**
  > *"Why do we use functions in programming, and how does a weighted average relate to how Machine Learning models make predictions?"*
  * **How to answer:** Mention reusability, modularity, and testing for functions; then explain that a weighted average ($\sum w_i x_i$) is literally how linear regression and neural networks combine input features with learned weights.

---

## 6. End-of-Lesson Checklist (Your Action Items)

### A. Quick Quiz (Reply with your answers!)
1. In the equation $\text{Final Score} = (80 \times 0.4) + (70 \times 0.6)$, what do $0.4$ and $0.6$ represent in Machine Learning terminology?
2. What is the difference between a **scalar** (single number) and a **vector** (list of numbers)?
3. In the Python function `calculate_weighted_score(sba_score, exam_score, sba_weight=0.4, exam_weight=0.6)`, what happens if you call `calculate_weighted_score(80, 70)` without passing `sba_weight`?

### B. Practical Tasks
1. Write a Python function `class_average(scores)` that takes a list of numbers (e.g., `[78, 85, 62, 90]`) and returns the mean **without** using any external libraries.
2. Modify `assign_grade` so it handles invalid scores (e.g., if someone enters `-5` or `105`, return `"Invalid Score"`).

### C. GitHub Project Task
1. Create a GitHub account (if you don't have one) and create a new repository named `cs-masters-journey`.
2. Inside it, create a folder `module-01-foundations/` and push a file `sba_calculator.py` containing your functions and a `README.md` explaining what the script does.

### D. What to Study Next
* **Lesson 2:** *Data Structures (Lists & Dictionaries) + Python Loops + Descriptive Statistics (Median, Mode, Variance, and Standard Deviation)* — so we can analyze whole classrooms of data and understand how spread out scores are.

---

**Your turn!** Reply with your answers to the **3 Quiz questions** (and paste your `class_average` function if you'd like me to review it), and we will mark Lesson 1 complete and move to Lesson 2!