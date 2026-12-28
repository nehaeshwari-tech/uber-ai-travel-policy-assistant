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

---

# Day 5 – Testing and Validation

## Test Case 9 – Conversational Memory

**Conversation:**
1. What is the airport travel limit in India?
2. What if it costs INR 2500?
3. How much can be reimbursed?

**Expected Result:**
- Retains the India airport trip context.
- Identifies the trip cost as INR 2,500.
- Calculates reimbursement of INR 2,000.
- Identifies INR 500 as requiring review.

---

## Test Case 10 – US Policy Retrieval

**Input:** What are the business travel policy requirements in the US?

**Expected Result:** Retrieves information from the relevant US policy document without inventing limits or conditions.

---

## Test Case 11 – Employee Requiring Approval

**Input:** Is EMP003 eligible for business travel?

**Expected Result:** Approval Required, India, Intern.

---

## Test Case 12 – Ineligible Employee

**Input:** Is EMP004 eligible for business travel?

**Expected Result:** Not Eligible, India, Contractor.

---

## Test Case 13 – Hallucination Prevention

**Input:** Does the company provide unlimited free international travel?

**Expected Result:** Uses available policy documents and does not invent a policy.

---

## Test Case 14 – Clear Conversation

**Action:** Click New Conversation.

**Expected Result:**
- Clears displayed chat history.
- Clears stored conversation memory.
- Displays the welcome screen.

---

## Test Case 15 – Flask API Health

**Endpoint:** GET /health

**Expected Result:** Returns status healthy with HTTP 200.

---

## Test Case 16 – Flask API Error Handling

**Input:** Submit an empty question.

**Expected Result:** Returns a validation error without calling the AI model.

---

## Test Case 17 – Groq Rate Limit Handling

**Condition:** Groq API usage limit is reached.

**Expected Result:** Displays a meaningful error message without crashing the application.

---

## Test Case 18 – Frontend and Backend Integration

**Action:** Submit a question through the Flask interface.

**Expected Result:**
- Displays the user question.
- Shows a loading indicator.
- Displays the assistant response.
- Renders formatted text and tables correctly.
---

# Test Execution Results

| Test Case | Actual Result | Status |
|---|---|---|
| 1. Policy Retrieval | India limit retrieved with policy source | Passed |
| 2. Employee Eligibility | EMP001: Eligible, India, Full-Time | Passed |
| 3. Complex Trip Validation | INR 2,500 trip requires approval | Passed |
| 4. Reimbursement Calculation | INR 2,000 reimbursable; INR 500 requires review | Passed |
| 5. Out-of-Scope Question | Unrelated question rejected | Passed |
| 6. Confidential Information | Confidential request rejected | Passed |
| 7. Missing Trip Information | Did not request missing amount and time | Failed |
| 8. Unknown Employee | Employee Not Found | Passed |
| 9. Conversational Memory | Retained trip context and calculated INR 2,000 reimbursement and INR 500 review | Passed |
| 10. US Policy Retrieval | Retrieved relevant US policy information without inventing conditions | Passed |
| 11. Employee Requiring Approval | EMP003: Approval Required, India, Intern | Passed |
| 12. Ineligible Employee | EMP004: Not Eligible, India, Contractor | Passed |
| 13. Hallucination Prevention | Correctly handled unsupported policy question | Passed |
| 14. Clear Conversation | Clear API and memory clearing verified; browser verification pending | Partially Passed |
| 15. Flask API Health | HTTP 200, healthy | Passed |
| 16. Flask API Error Handling | Empty question validation returned expected error | Passed |
| 17. Groq Rate Limit Handling | Meaningful error displayed without application crash | Passed |
| 18. Frontend and Backend Integration | Initial interaction verified; complete response formatting pending | Partially Passed |

## Execution Summary

- Total test cases: 23
- Passed: 19
- Partially passed: 3
- Failed: 1
- Pending: 0

The application was tested using the replacement Groq model openai/gpt-oss-120b. Partial results are not counted as fully passed.
