import sys
import urllib.request
import json

def fetch_activity(username):
    url = f"https://api.github.com/users/{username}/events"
    try:
        with urllib.request.urlopen(url) as response:
            if response.status == 404:
                return {"error": "Invalid username"}
            elif response.status in (403, 429):
                return {"error": "Rate limit exceeded"}
            else:
                return json.loads(response.read().decode())
    except Exception:
        return {"error": "Network error"}

def parse_events(events):
    events_list = []
    for event in events:
        repo = event.get("repo", {}).get("name", "unknown/repo")
        etype = event.get("type")

        if etype == "PushEvent":
            branch = event.get("payload", {}).get("ref", "")
            commits = event.get("payload", {}).get("commits", [])
            if commits:
                action = f"pushed {len(commits)} commits to {branch}"
            else:
                action = f"pushed changes to {branch}"
            formatted = f"{action} in {repo}"

        elif etype == "PullRequestEvent":
            pr_number = event.get("payload", {}).get("pull_request", {}).get("number")
            action = event.get("payload", {}).get("action", "")
            formatted = f"{action} pull request #{pr_number} in {repo}"

        elif etype == "IssuesEvent":
            issue = event.get("payload", {}).get("issue", {})
            issue_number = issue.get("number")
            issue_title = issue.get("title", "")
            action = event.get("payload", {}).get("action", "")
            formatted = f"{action} issue #{issue_number} (\"{issue_title}\") in {repo}"

        elif etype == "IssueCommentEvent":
            issue = event.get("payload", {}).get("issue", {})
            issue_number = issue.get("number")
            issue_title = issue.get("title", "")
            formatted = f"commented on issue #{issue_number} (\"{issue_title}\") in {repo}"

        elif etype == "WatchEvent":
            formatted = f"starred {repo}"

        else:
            formatted = f"performed {etype} in {repo}"

        events_list.append(formatted)
    return events_list

def display_events(events_list):
    for event in events_list:
        print(event)

def main():
    if len(sys.argv) < 2:
        print("Usage: github-activity <username>")
        sys.exit(1)

    username = sys.argv[1]
    response = fetch_activity(username)

    if "error" in response:
        print(response["error"])
        sys.exit(1)

    events = parse_events(response)
    if not events:
        print("No recent activity found.")
        sys.exit(0)

    display_events(events)

main()