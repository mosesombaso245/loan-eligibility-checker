# TASK 4: AI Loan Eligibility Checker

print("=" * 50)
print("AI LOAN ELIGIBILITY CHECKER")
print("=" * 50)

# Input customer details
customer_name = input("Enter Customer Name: ")
age = int(input("Enter Age: "))
monthly_income = float(input("Enter Monthly Income (KES): "))
credit_score = int(input("Enter Credit Score: "))

# Check eligibility
if monthly_income >= 30000 and credit_score >= 700:
    decision = "APPROVED"
    reason = "You meet the minimum income and credit score requirements."
    ai_advice = "Congratulations! Borrow responsibly and maintain your credit score."
elif monthly_income < 30000 and credit_score < 700:
    decision = "REJECTED"
    reason = "Both income and credit score are below minimum requirements."
    ai_advice = "Work on increasing your income and improving your credit score."
elif monthly_income < 30000:
    decision = "REJECTED"
    reason = "Monthly income is below the minimum requirement of KES 30,000."
    ai_advice = "Consider increasing your income sources before reapplying."
else:
    decision = "REJECTED"
    reason = "Credit score is below the minimum requirement of 700."
    ai_advice = "Focus on improving your credit score by paying bills on time."

# Display results
print("\n" + "=" * 50)
print("LOAN ELIGIBILITY DECISION")
print("=" * 50)
print(f"Customer Name: {customer_name}")
print(f"Age: {age}")
print(f"Monthly Income: KES {monthly_income:,.2f}")
print(f"Credit Score: {credit_score}")
print(f"\nDecision: {decision}")
print(f"Reason: {reason}")
