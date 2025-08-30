from datetime import datetime, timedelta
from langchain.tools import tool  # Add this import if using langchain's tool decorator

@tool
def check_calendar(date:str = "today") -> str:
    """
    Check google calendar for a given day or date range and summarize events. Checks for all the appointments, meetings, and reminders scheduled for that day.  
    Use this when user asks about schedule availability, free time, or meeting conflicts.
    args:
        date: day, date or date range to check calendar like, today, tomorrow, next 3 days, this week.Options : "today", "tomorrow", or YYYY-MM-DD format
    returns:
        Detailed schedule showing meetings, busy times, and available time slots for planning

    """
    # Mock calendar data simulating real Google Calendar API responses
    mock_calendar_data = {
        "today": [
            {"time": "09:00 AM - 10:00 AM", "event": "Team Standup Meeting"},
            {"time": "11:00 AM - 12:00 PM", "event": "Project Planning Session"},
            {"time": "02:00 PM - 03:00 PM", "event": "Client Call"},
            {"time": "04:00 PM - 05:00 PM", "event": "Code Review"}
        ],
        "tomorrow": [
            {"time": "10:00 AM - 11:00 AM", "event": "Marketing Strategy Meeting"},
            {"time": "01:00 PM - 02:00 PM", "event": "Product Demo"},
            {"time": "03:00 PM - 04:00 PM", "event": "One-on-One with Manager"}
        ],
        
    }
    # Get data for requested date (today)
    events = mock_calendar_data.get(date.lower(),[])
    if not events:
        return f"No events scheduled for {date}.Its a free day!"
    
    # Calculate busy vs free time (assuming 8-hour workday: 9 AM - 5 PM)
    total_workday_minutes = 8 * 60  # 480 minutes


    # Calculate busy minutes from events
    for item in events:
        start_str, end_str = item["time"].split(" - ")
        start_time = datetime.strptime(start_str, "%I:%M %p")
        end_time = datetime.strptime(end_str, "%I:%M %p")
        busy_minutes = (end_time - start_time).seconds // 60

    free_minutes = total_workday_minutes - busy_minutes
    
    # Format response
    response = f"📅 Schedule for {date}:\n\n"
    response += "🗓️ Scheduled:\n"
    
    for item in events:
        response += f"• {item['time']} - {item['event']}\n"
    
    response += f"\n⏰ Time Analysis:\n"
    response += f"• Busy: {busy_minutes//60}h {busy_minutes%60}m\n"
    response += f"• Available: {free_minutes//60}h {free_minutes%60}m\n"
    
    if free_minutes >= 120:  # 2+ hours free
        response += f"✅ Good availability for longer projects"
    elif free_minutes >= 60:  # 1+ hour free
        response += f"⚠️ Limited time - best for shorter tasks"
    else:
        response += f"❌ Very busy day - minimal time for new work"
    
    return response

#  Unit test using langchain
if __name__ == "__main__":
    # Test different dates
    dates = ["today", "tomorrow", "2025-10-10"]
    for dt in dates:
        result = check_calendar(dt)
        print(f"Date: {dt}\n{result}\n")

    # Inspect tool metadata  
    print("\n=== Tool Metadata (What LLM Sees) ===")
    print(f"tool name: {check_calendar.__name__}")
    print(f"tool description: {check_calendar.__doc__}")
