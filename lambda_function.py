import json
import boto3
import os

dynamodb = boto3.resource('dynamodb')

TABLE_NAME = os.environ.get("TABLE_NAME", "Employee")

table = dynamodb.Table(TABLE_NAME)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    method = event["requestContext"]["http"]["method"]

    if method == "GET":
        return get_employee(event)

    elif method == "POST":
        return create_employee(event)

    elif method == "PUT":
        return update_employee(event)

    elif method == "DELETE":
        return delete_employee(event)

    return response(400, {"message": "Unsupported method"})


def create_employee(event):

    body = json.loads(event.get("body", "{}"))

    table.put_item(
        Item={
            "id": str(body["id"]),
            "name": body["name"],
            "role": body["role"]
        }
    )

    return response(200, {
        "message": "Employee created successfully"
    })


def get_employee(event):

    query = event.get("queryStringParameters") or {}

    employee_id = query.get("id")

    result = table.get_item(
        Key={
            "id": employee_id
        }
    )

    employee = result.get("Item")

    if not employee:
        return response(404, {
            "message": "Employee not found"
        })

    return response(200, employee)


def update_employee(event):

    body = json.loads(event.get("body", "{}"))

    table.update_item(
        Key={
            "id": str(body["id"])
        },
        UpdateExpression="SET #n=:name,#r=:role",
        ExpressionAttributeNames={
            "#n": "name",
            "#r": "role"
        },
        ExpressionAttributeValues={
            ":name": body["name"],
            ":role": body["role"]
        }
    )

    return response(200, {
        "message": "Employee updated successfully"
    })


def delete_employee(event):

    query = event.get("queryStringParameters") or {}

    employee_id = query.get("id")

    table.delete_item(
        Key={
            "id": employee_id
        }
    )

    return response(200, {
        "message": f"Employee {employee_id} deleted"
    })