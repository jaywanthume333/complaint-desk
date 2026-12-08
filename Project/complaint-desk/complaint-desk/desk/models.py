from typing import Literal

from pydantic import BaseModel, Field


class Complaint(BaseModel):
    """
    Complaint model for the complaint desk application.
    """

    complaint_id: str = Field(pattern=r"^C\d{3}$", description="Unique identifier for the complaint that start with C than exactly 3 digits")
    customer_id: str = Field(pattern=r"^SB\d{4}$", description="Customer identifier that start with SB than exactly 4 digits")
    channel: Literal ["app","branch","email","phone"] 
    text: str = Field(min_length=10, description="Complaint text with a minimum of 10 characters")

class Triage(BaseModel):
    """
    Triage model for the complaint desk application.
    """
    category: Literal["Card", "Loan," "Account", "Digital"] = Field(description="Category of the complaint")
    urgency: Literal["low", "medium", "high"] = Field(description="Urgency level of the complaint")
    reason: str = Field(min_length=3,max_length=200, description="Reason for the complaint with a minimum of 3 characters")    