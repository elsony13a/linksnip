# LinkSnip — Serverless URL Shortener

A serverless URL shortener built on AWS as part of the SkillMe Cloud / AWS Internship.

**Live demo:** http://shortherlink-elsony.s3-website.eu-north-1.amazonaws.com/

## Architecture

- **Amazon S3** — hosts the static landing page (`index.html`)
- **Amazon API Gateway (HTTP API)** — two routes:
  - `POST /shorten` → creates a short code
  - `GET /{code}` → redirects to the long URL
- **AWS Lambda (Python)** — two functions:
  - `shorten` reads a `url` from the request body and returns a random 6-character code
  - `redirect` reads `code` from `event['pathParameters']` and returns a `302` response with a `Location` header, or `404` for unknown codes
- **Amazon CloudWatch Logs** — requests and errors from both functions

## Week 1 — Safe AWS Setup & Landing Page

- Secured the AWS account: MFA on the root user, a separate IAM user for daily work, and a budget alert
- Built the landing page and hosted it as a static website on S3

## Week 2 — Shorten & Redirect

- Created the `shorten` and `redirect` Lambda functions in Python
- Created an HTTP API with `POST /shorten` and `GET /{code}` routes and enabled CORS
- Connected the landing page to `POST /shorten` with `fetch`, so it now displays a real short link returned by the API
- Visiting a hardcoded code (for example `/abc123`) redirects to the right website, and unknown codes return `404`

### Why new codes do not redirect yet

The two Lambda functions do not share memory. The `shorten` function generates a code but has nowhere to save it, and the `redirect` function only knows a small hardcoded dictionary of codes. Lambda memory is temporary and separate for every function, so it is not a place to store data.

That is why the next step is a database: in Week 3, codes will be saved in DynamoDB so any code created by `shorten` can be looked up and redirected by `redirect`.

## Roadmap

- **Week 3:** Store links in DynamoDB so created codes actually redirect
- **Week 4:** CloudFront for HTTPS and global delivery

## Built by

Ibrahim Sayed — SkillMe Cloud / AWS Internship
