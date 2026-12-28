# Day 1 – Prompt Engineering

## 1. P.T.C.F. Framework

P.T.C.F. represents Persona, Task, Context and Format.

### Prompt

Persona:
You are a corporate travel policy assistant.

Task:
Summarize the supplied policy document.

Context:
Use only the supplied fictional company policy.

Format:
Return a short summary followed by important policy rules.

## 2. Role-Based Prompting

### Prompt

You are a corporate travel policy analyst.

Identify the important rules in the supplied document.
Do not add information that is not present.

## 3. Few-Shot Prompting

### Prompt

Classify the supplied policy into one of these categories:
travel, airport, eligibility, expense, cancellation or approval.

Example 1:
Document: Rules for airport transportation.
Category: airport

Example 2:
Document: Rules for employee expense claims.
Category: expense

Now classify the supplied policy.

## 4. Structured Output Prompting

### Prompt

Extract information from the supplied policy and return
the result as JSON.

Use the following structure:

{
    "policy_type": "",
    "country": "",
    "important_rules": [],
    "summary": ""
}

Use null when information is not available.
Do not invent policy rules.