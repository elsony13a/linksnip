import json
import secrets
import string


def lambda_handler(event, context):
    body = json.loads(event.get("body") or "{}")
    url = body.get("url", "").strip()

    if not url:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "url is required"}),
        }

    alphabet = string.ascii_letters + string.digits
    code = "".join(secrets.choice(alphabet) for _ in range(6))

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"code": code, "url": url}),
    }
