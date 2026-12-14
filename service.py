
# service.py

requests = []


def add_request(citizen, category, description):
    request = {
        "id": len(requests) + 1,
        "citizen": citizen,
        "category": category,
        "description": description,
        "status": "Open"
    }

    requests.append(request)
    return request


def get_requests():
    return requests
