# GitHub User Activity CLI

A simple command-line tool to fetch and display recent GitHub activity for any user.  
It uses the public GitHub API and only built-in Python modules (no external dependencies).

---

## ✨ Features
- Fetches recent events (pushes, issues, pull requests, stars, comments) for a given GitHub username.
- Formats raw JSON into human-readable activity summaries.
- Handles errors gracefully:
  - Invalid usernames
  - API rate limits
  - Network issues
  - Empty activity lists
- Lightweight and dependency-free.
