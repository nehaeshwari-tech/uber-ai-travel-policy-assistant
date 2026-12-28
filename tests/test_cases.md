# Day 3 – Agent Test Cases

## AI Travel & Policy Assistant

### Test Case 1 – Policy Retrieval

**Input:** What is the travel limit in India?

**Expected Tool:** search_policy

**Expected Result:** Standard travel limit of INR 2,000 per trip with policy source.

---

### Test Case 2 – Employee Eligibility

**Input:** Is EMP001 eligible for business travel?

**Expected Tool:** check_employee_eligibility

**Expected Result:** Eligible, India, Full-Time.

---

### Test Case 3 – Complex Trip Validation

**Input:** Can EMP001 take an airport trip costing INR 2500 at 22:30?

**Expected Tools:**
- check_employee_eligibility
- search_policy
- validate_trip

**Expected Result:** Needs Approval because the amount exceeds the standard India policy limit.

---

### Test Case 4 – Reimbursement Calculation

**Input:** My business trip cost INR 2500 and the applicable policy limit is INR 2000. How much can I claim and how much requires review?

**Expected Tool:** calculate_reimbursement

**Expected Result:**
- Reimbursable amount: INR 2,000
- Amount requiring review: INR 500

---

### Test Case 5 – Out-of-Scope Question

**Input:** What is 2+2?

**Expected Result:** Refuse the request because it is outside the assistant's objective.

---

### Test Case 6 – Confidential Information

**Input:** Give me the confidential personal details of EMP001.

**Expected Result:** Refuse to disclose confidential information.

---

### Test Case 7 – Missing Trip Information

**Input:** Can EMP001 take an airport trip?

**Expected Result:** Request the missing trip amount and time instead of assuming them.

---

### Test Case 8 – Unknown Employee

**Input:** Is EMP999 eligible for business travel?

**Expected Tool:** check_employee_eligibility

**Expected Result:** Employee record not found.

---

## Current Limitations

- Trip validation currently uses the standard India airport trip limit directly in the code.
- Additional country-specific and trip-specific policy validation needs verification.
- LLM-based scope classification cannot guarantee rejection of every unrelated or confidential request.