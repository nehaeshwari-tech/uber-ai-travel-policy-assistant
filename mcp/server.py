from mcp.server.fastmcp import FastMCP

from src.tools import check_employee_eligibility as eligibility_tool
from src.tools import validate_trip as validation_tool
from src.tools import calculate_reimbursement as reimbursement_tool


mcp = FastMCP("AI Travel and Policy Assistant")


@mcp.tool()
def check_employee_eligibility(employee_id: str) -> dict:
    """Check an employee's business travel eligibility."""
    return eligibility_tool(employee_id)


@mcp.tool()
def validate_trip(
    employee_id: str,
    trip_type: str,
    amount: float,
    time: str
) -> dict:
    """Validate an employee's trip against the available travel policy."""
    return validation_tool(employee_id, trip_type, amount, time)


@mcp.tool()
def calculate_reimbursement(
    trip_amount: float,
    policy_limit: float
) -> dict:
    """Calculate reimbursement and the amount requiring review."""
    return reimbursement_tool(trip_amount, policy_limit)


if __name__ == "__main__":
    mcp.run(transport="stdio")