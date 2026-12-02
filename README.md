# Employee API

Serverless Employee CRUD API using:

- AWS Lambda
- API Gateway
- DynamoDB
- Python

## APIs

### Create Employee

POST

```json
{
  "id": "101",
  "name": "Shoban",
  "role": "Lead Software Engineer"
}
```

### Get Employee

GET

```text
?id=101
```

### Update Employee

PUT

```json
{
  "id": "101",
  "name": "Shoban Babu",
  "role": "Senior Lead Engineer"
}
```

### Delete Employee

DELETE

```text
?id=101
```