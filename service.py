
# service.py

requests = []


def add_request(citizen, category, description, priority="Medium"):
    allowed_priorities = ["Low", "Medium", "High"]

    if priority not in allowed_priorities:
        raise ValueError("Priority must be Low, Medium, or High.")

    request = {
        "id": len(requests) + 1,
        "citizen": citizen,
        "category": category,
        "description": description,
        "priority": priority,
        "status": "Open"
    }

    requests.append(request)
    return request


def get_requests():
    return requests
