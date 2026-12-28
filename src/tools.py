import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
EMPLOYEE_FILE = BASE_DIR / "data" / "employees.csv"


def check_employee_eligibility(employee_id):
    """
    Check the travel eligibility status of an employee.
    """

    employee_id = employee_id.strip().upper()

    with open(EMPLOYEE_FILE, mode="r", encoding="utf-8") as file:
        employees = csv.DictReader(file)

        for employee in employees:
            if employee["employee_id"] == employee_id:
                return {
                    "status": employee["eligibility_status"],
                    "country": employee["country"],
                    "employee_type": employee["employee_type"]
                }

    return {
        "status": "Employee Not Found",
        "message": "No matching employee record was found."
    }

from decimal import Decimal, InvalidOperation


def calculate_reimbursement(trip_amount, policy_limit):
    """
    Calculate the reimbursable amount and amount requiring review.
    """

    try:
        amount = Decimal(str(trip_amount))
        limit = Decimal(str(policy_limit))

        if not amount.is_finite() or not limit.is_finite():
            raise ValueError

        if amount < 0 or limit < 0:
            raise ValueError

    except (InvalidOperation, ValueError):
        return {"error": "Amount and policy limit must be valid non-negative numbers."}

    reimbursable = min(amount, limit)
    review_amount = max(amount - limit, Decimal("0"))

    return {
        "reimbursable_amount": float(reimbursable),
        "amount_requiring_review": float(review_amount)
    }

from datetime import datetime


def validate_trip(employee_id, trip_type, amount, time):
    """
    Validate employee eligibility and the standard India airport trip limit.
    """

    employee = check_employee_eligibility(employee_id)

    if employee["status"] == "Employee Not Found":
        return {
            "status": "Employee Not Found",
            "reason": "Cannot validate the trip without a matching employee."
        }

    if employee["status"] == "Not Eligible":
        return {
            "status": "Not Eligible",
            "reason": "The employee is not eligible for business travel."
        }

    if employee["status"] == "Approval Required":
        return {
            "status": "Needs Approval",
            "reason": "Employee travel eligibility requires approval."
        }

    try:
        trip_amount = Decimal(str(amount))

        if not trip_amount.is_finite() or trip_amount < 0:
            raise ValueError

    except (InvalidOperation, ValueError):
        return {
            "status": "Invalid Amount",
            "reason": "Enter a valid non-negative trip amount."
        }

    try:
        datetime.strptime(time, "%H:%M")
    except (ValueError, TypeError):
        return {
            "status": "Invalid Time",
            "reason": "Enter time in HH:MM format."
        }

    if trip_type.strip().lower() != "airport":
        return {
            "status": "Policy Verification Required",
            "reason": "The policy limit for this trip type has not been verified."
        }

    if employee["country"] != "India":
        return {
            "status": "Policy Verification Required",
            "reason": "The country-specific policy limit has not been verified."
        }

    policy_limit = Decimal("2000")

    if trip_amount > policy_limit:
        return {
            "status": "Needs Approval",
            "reason": "The trip exceeds the standard India policy limit of INR 2,000."
        }

    return {
        "status": "Within Standard Limit",
        "reason": "The eligible employee's trip is within the standard India policy limit."
    }