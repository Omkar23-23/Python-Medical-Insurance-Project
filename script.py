"""
Medical Insurance Cost Estimator

This project estimates medical insurance costs based on
age, sex, BMI, number of children, and smoking status.
"""

# -----------------------------
# Initial Person Details
# -----------------------------
age = 28
sex = 0  # 0 = Female, 1 = Male
bmi = 26.2
num_of_children = 3
smoker = 0  # 0 = Non-smoker, 1 = Smoker


# -----------------------------
# Insurance Cost Formula
# -----------------------------
insurance_cost = (
    250 * age
    - 128 * sex
    + 370 * bmi
    + 425 * num_of_children
    + 24000 * smoker
    - 12500
)

print("This person's insurance cost is " + str(insurance_cost) + " rupees.")


# ==================================================
# Age Factor Analysis
# ==================================================
age += 4

new_insurance_cost = (
    250 * age
    - 128 * sex
    + 370 * bmi
    + 425 * num_of_children
    + 24000 * smoker
    - 12500
)

change_in_insurance_cost = new_insurance_cost - insurance_cost

print(
    "The change in cost of insurance after increasing the age by 4 years is "
    + str(change_in_insurance_cost)
    + " rupees."
)


# ==================================================
# BMI Factor Analysis
# ==================================================
age = 28
bmi += 3.1

new_insurance_cost = (
    250 * age
    - 128 * sex
    + 370 * bmi
    + 425 * num_of_children
    + 24000 * smoker
    - 12500
)

change_in_insurance_cost = new_insurance_cost - insurance_cost

print(
    "The change in estimated insurance cost after increasing BMI by 3.1 is "
    + str(change_in_insurance_cost)
    + " rupees."
)


# ==================================================
# Male vs Female Analysis
# ==================================================
bmi = 26.2
sex = 1

new_insurance_cost = (
    250 * age
    - 128 * sex
    + 370 * bmi
    + 425 * num_of_children
    + 24000 * smoker
    - 12500
)

change_in_insurance_cost = new_insurance_cost - insurance_cost

print(
    "The change in estimated cost for being male instead of female is "
    + str(change_in_insurance_cost)
    + " rupees."
)
