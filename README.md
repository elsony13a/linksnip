# LinkSnip — Serverless URL Shortener

Week 1 milestone of the SkillMe Cloud / AWS internship:
**Safe AWS Setup & Landing Page on S3.**

> Live link: _(paste your S3 website URL here after uploading, e.g.
> `http://linksnip-week1.s3-website-ap-south-1.amazonaws.com`)_

![LinkSnip landing page](screenshot.png)
_(Add a screenshot of the live page here before posting on LinkedIn.)_

## What I did in Week 1

- Set up a secure AWS account: MFA on the root user, stopped using root,
  created an MFA-protected IAM admin user, and set a $1/month budget alert
  in AWS Budgets with email alerts.
- Picked one region for all resources: **ap-south-1**.
- Built this landing page (HTML + CSS + JavaScript, single `index.html`):
  an input for a long URL, a Shorten button, and a result area.
- Hosted it as a static website on Amazon S3 with public read access.
- Clicking **Shorten** shows a placeholder short link **without reloading
  the page** (`event.preventDefault()`), and the **Copy** button copies it
  with `navigator.clipboard.writeText`.

## The plan (how LinkSnip will work)

1. The user pastes a long URL in this page.
2. The page calls an **API** (API Gateway) with the URL.
3. A **Lambda function** creates a short code (e.g. `abc123`).
4. **DynamoDB** stores the mapping: short code → long URL.
5. Anyone opening `linksnip.app/abc123` is redirected to the original URL.

Week 2 builds steps 2–5: the shorten API and the redirect.

## Architecture (Week 1)

```
User browser
    │
    ▼
Amazon S3 (static website hosting) ── index.html + error.html
```

Planned full architecture:

```
User ──► S3 (landing page) ──► API Gateway ──► Lambda (create short code)
                                                      │
                                                      ▼
                                               DynamoDB (code → URL)
User ──► short link ──► Lambda (redirect) ──► original URL
```

## How to deploy (S3 static hosting)

1. Create a bucket (e.g. `linksnip-week1`), same region as everything else.
2. Turn **off** Block Public Access for this bucket and add a bucket policy
   allowing `s3:GetObject` for everyone on this bucket.
   (A 403 Forbidden error means Block Public Access is still on or the
   bucket policy is missing.)
3. Enable **Static website hosting**: index document `index.html`,
   error document `error.html`.
4. Upload `index.html` and `error.html`, then open the bucket website URL.

## Files

- `index.html` — the landing page (form, fake short-link demo, Copy button)
- `error.html` — simple 404 page for S3 static hosting
- `README.md` — this file
- `screenshot.png` — add a screenshot of the live page here

Built by Ibrahim — second-year CS student, SkillMe AWS Internship, Dec 2026.
