import json
from langchain.tools import tool
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

@tool
def check_emails(timeframe:str = "today") -> str:
    """
        check gmail for new emails in the specified timeframe and identify urgent ones.
        args:

            timeframe: timeperiod to check emails like, today, last 48 hrs or so, this week.
        returns:
            str: summary of  emails, including total count of unread emails and urgent ones.

    """
    # Mock API response by simulating email checking
    mock_email_data = {
        "today": {
            "unread": 7,
            "urgent": 2,
            "urgent_subjects": ["URGENT: Client meeting moved", "Action required: Invoice approval"]
        },
        "last 24 hours": {
            "unread": 12, 
            "urgent": 3,
            "urgent_subjects": ["URGENT: Client meeting moved", "DEADLINE: Project submission", "Emergency: Server down"]
        },
        "this week": {
            "unread": 23,
            "urgent": 5,
            "urgent_subjects": ["Multiple urgent items from this week"]
        }
    }
    # Get data for requested timeframe (today)
    email_data = mock_email_data.get(timeframe.lower(), mock_email_data["today"])

    # Format response
    response = f"Email Status for {timeframe}:\n"
    response += f"• {email_data['unread']} unread emails total\n"
    response += f"• {email_data['urgent']} emails marked as urgent\n"

    if email_data['urgent'] > 0:
        response += f"• Urgent items need attention before starting other tasks"
    
    return response

#  Unit test using langchain 
if __name__ == "__main__":
    # Test different timeframes
    timeframes = ["today", "last 24 hours", "this week"]
    for tf in timeframes:
        result = check_emails(tf)
        print(f"Timeframe: {tf}\n{result}\n")

    # Inspect tool metadata  
    print("\n=== Tool Metadata (What LLM Sees) ===")
    print(f"tool name: {check_emails.name}")
    print(f"tool description: {check_emails.description}")
    schema = check_emails.args_schema.schema()
    print(f"tool args schema: {json.dumps(schema, indent=2)}")
      



