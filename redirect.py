import json

LINKS = {
    "abc123": "https://aws.amazon.com",
    "google": "https://www.google.com",
}


def lambda_handler(event, context):
    code = (event.get("pathParameters") or {}).get("code", "")
    url = LINKS.get(code)

    if not url:
        return {
            "statusCode": 404,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "code not found"}),
        }

    return {
        "statusCode": 302,
        "headers": {"Location": url},
        "body": "",
    }
