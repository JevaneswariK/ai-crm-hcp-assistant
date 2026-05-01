from agent.memory import save_data, update_data, get_data
from agent.llm import call_llm
from datetime import datetime


# Helper: Format values nicely for UI
def format_value(field, value):
    if not value:
        return ""

    value = str(value).strip()

    # HCP Name
    if field == "hcp_name":
        value = value.title()
        if value.startswith("Dr ") and not value.startswith("Dr."):
            value = value.replace("Dr ", "Dr. ")
        return value

    # Interaction Type
    if field == "interaction_type":
        value = value.lower()

        if "meet" in value:
            return "Meeting"
        elif "call" in value:
            return "Call"
        elif "visit" in value:
            return "Visit"

        return value.capitalize()

    # Sentiment → EMOJI ( FIXED)
    if field == "sentiment":
        value = value.lower()

        if "positive" in value:
            return "😊"
        elif "neutral" in value:
            return "😐"
        elif "negative" in value:
            return "😞"

        return value

    # Other fields
    if field in ["products", "materials"]:
        return value.capitalize()

    return value


# Log Interaction
def log_interaction_tool(data):
    formatted = {}

    # AUTO ADD DATE & TIME
    now = datetime.now()

    if "date" not in data or not data.get("date"):
        data["date"] = now.strftime("%Y-%m-%d")

    if "time" not in data or not data.get("time"):
        data["time"] = now.strftime("%H:%M")

    # FORMAT VALUES
    for k, v in data.items():
        if k != "intent":
            formatted[k] = format_value(k, v)

    saved = save_data(formatted)

    return {
        "action": "fill_form",
        "fields": saved,
        "message": "Interaction logged successfully"
    }


# Edit Interaction
def edit_interaction_tool(data):
    current = get_data()

    if not current:
        return {
            "action": "error",
            "message": "No interaction to edit. Please log first."
        }

    field = data.get("field")
    new_value = data.get("new_value")

    if field and new_value:
        current[field] = format_value(field, new_value)

    updated = update_data(current)

    return {
        "action": "update_form",
        "fields": updated,
        "message": "Interaction updated"
    }


# Detect Missing Fields
def detect_missing_tool(data):
    current = get_data()

    if not current:
        return {
            "action": "error",
            "message": "No interaction data available."
        }

    required_fields = [
        "hcp_name",
        "interaction_type",
        "products",
        "sentiment",
        "materials"
    ]

    missing = [f for f in required_fields if not current.get(f)]

    return {
        "action": "highlight_missing",
        "missing_fields": missing,
        "message": f"Missing fields: {', '.join(missing) if missing else 'None'}"
    }


#  Suggest Follow-up
def suggest_followup_tool(data):
    current = get_data()

    if not current:
        return {
            "action": "error",
            "message": "No interaction data available."
        }

    prompt = f"""
    You are a pharma sales assistant.

    Based on this interaction:
    {current}

    Give ONE short follow-up suggestion sentence.
    Return ONLY plain text.
    """

    result = call_llm(prompt)

    # Ensure clean string
    if isinstance(result, dict):
        result = "Follow up with the doctor next week."

    return {
        "action": "suggestion",
        "suggestion": str(result)
    }


# Summarize Interaction
def summarize_tool(text):
    current = get_data()

    if not current:
        return {
            "action": "summary",
            "summary": "No interaction available to summarize."
        }

    prompt = f"""
    Summarize this interaction in 2 short lines.

    Interaction:
    {current}

    Return ONLY plain text.
    """

    result = call_llm(prompt)

    # Ensure clean string
    if isinstance(result, dict):
        result = "Discussion completed with the doctor. Positive response and materials shared."

    return {
        "action": "summary",
        "summary": str(result)
    }