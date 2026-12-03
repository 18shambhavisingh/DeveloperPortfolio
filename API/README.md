# Q3 — API Interaction with Python (CO3)

A Python script that calls the **GitHub REST API**, reads the JSON response, and saves
both the raw data and a readable summary. No API key is needed, and the script uses only
the standard library (`urllib`, `json`, `argparse`), so it runs anywhere with Python 3.8+.

## Files

| File | What it is |
| --- | --- |
| [`fetch_github.py`](fetch_github.py) | The script: builds the request, decodes JSON, handles errors, writes the output files |
| [`github_response.json`](github_response.json) | Raw JSON returned by `GET /users/18shambhavisingh` (real response, unedited) |
| [`repos_response.json`](repos_response.json) | Raw JSON returned by `GET /users/18shambhavisingh/repos` (real response, unedited) |
| [`api_summary.txt`](api_summary.txt) | Parsed summary produced by the script |

## Endpoints used

| Method | URL | Purpose |
| --- | --- | --- |
| `GET` | `https://api.github.com/users/18shambhavisingh` | Profile details: name, bio, company, location, followers, repository count |
| `GET` | `https://api.github.com/users/18shambhavisingh/repos?per_page=100&sort=updated` | The public repository list with languages and timestamps |

## How to run

```bash
# from the API folder
python fetch_github.py

# or with options
python fetch_github.py --user 18shambhavisingh --out .
```

The script prints the summary to the console and writes `github_response.json`,
`repos_response.json` and `api_summary.txt` into the chosen output folder.

## Real output

Captured on 3 December 2026:

```text
GET https://api.github.com/users/18shambhavisingh
GET https://api.github.com/users/18shambhavisingh/repos?per_page=100&sort=updated

GitHub API summary
============================================================
Fetched at      : 2026-12-03 06:07:16 UTC
Profile         : https://github.com/18shambhavisingh
Name            : Shambhavi Singh
Username        : 18shambhavisingh
Bio             : BCA AI & DS Student | K.R. Mangalam University | Python | HTML | CSS | Git | GitHub
Company         : Kr Mangalam University, Sohna
Location        : Gurugram, Haryana
Public repos    : 4
Followers       : 2
Following       : 2
Account created : 2026-11-11T08:01:25Z
Languages used  : HTML, Python

Most recently active / most starred repositories
------------------------------------------------------------
- trackup-productivity-system  [Python]  stars=0  updated=2026-12-02T17:04:07Z
- DeveloperPortfolio  [Python]  stars=0  updated=2026-12-01T21:32:47Z
- CampusMart_Capstone  [HTML]  stars=0  updated=2026-11-29T11:10:42Z
- 18shambhaviSingh  [no language]  stars=0  updated=2026-11-23T16:44:08Z
```

## How the request/response cycle works

1. **Build the request** — `urllib.request.Request` sets the URL and HTTP headers.
   GitHub requires a `User-Agent`; the `Accept` header asks for JSON.
2. **Send the request** — `urlopen()` performs the GET and returns a response object.
3. **Read and decode** — `response.read().decode("utf-8")` gives text, then
   `json.loads()` turns it into Python dictionaries and lists.
4. **Process the data** — fields such as `login`, `public_repos` and each repo's
   `language` are read with `.get()`, which avoids crashes on missing keys.
5. **Save** — `json.dumps(..., indent=2)` writes readable JSON; a second function
   produces the text summary.

## Error handling

| Situation | What the script does |
| --- | --- |
| Network unreachable / DNS failure | Catches `URLError` and prints the reason |
| Request takes too long | 15-second timeout, reports a timeout error |
| Unknown username | `HTTP 404` → "resource not found" message |
| Too many requests | `HTTP 403` → reads `X-RateLimit-Remaining` and `X-RateLimit-Reset` and explains how to recover |
| Body is not JSON | Catches `JSONDecodeError` |
| Unexpected JSON shape | Checks that the user endpoint returned an object and the repos endpoint returned a list |

Unauthenticated GitHub requests are limited to **60 per hour** per IP address; the script
reports the limit clearly instead of failing with a stack trace.

## What this demonstrates

- Sending an HTTP GET request and setting request headers.
- Consuming a REST API and parsing JSON into Python objects.
- Handling real-world failure modes (404, 403, timeouts, bad payloads).
- Persisting raw data for reproducibility and deriving a readable report from it.
