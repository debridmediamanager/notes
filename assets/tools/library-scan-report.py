"""Show Jellyfin or Emby library options and scheduled tasks that can read a mount."""

import argparse
from datetime import timedelta
from getpass import getpass
from http.client import HTTPConnection, HTTPSConnection, HTTPException
import json
import sys
from urllib.parse import urlsplit


OPTIONS = {
    "EnableRealtimeMonitor": "Real-time monitoring",
    "EnableTrickplayImageExtraction": "Trickplay images",
    "ExtractTrickplayImagesDuringLibraryScan": "Trickplay images during scans",
    "EnableChapterImageExtraction": "Chapter images / preview thumbnails",
    "ExtractChapterImagesDuringLibraryScan": "Chapter images / preview thumbnails during scans",
    "EnableMarkerDetection": "Intro marker detection",
    "EnableMarkerDetectionDuringLibraryScan": "Intro marker detection during scans",
}

def get_rows(connection, base_path, route, headers):
    connection.request("GET", base_path + route, headers=headers)
    response = connection.getresponse()
    if response.status != 200:
        hint = ""
        if response.status in (401, 403):
            hint = ". Check that the API key is valid for this server."
        elif 300 <= response.status < 400:
            hint = ". Enter the final server URL, including its base path."
        raise ValueError(f"{route} returned HTTP {response.status}{hint}")
    rows = json.load(response)
    if not isinstance(rows, list):
        raise ValueError(f"{route} did not return a list")
    return rows


def describe_trigger(trigger):
    kind = trigger.get("Type")
    interval = trigger.get("IntervalTicks")
    if kind == "IntervalTrigger" and isinstance(interval, int) and interval > 0:
        for unit, ticks in (("hour", 36_000_000_000), ("minute", 600_000_000)):
            count, remainder = divmod(interval, ticks)
            if not remainder:
                return f"every {count} {unit}{'s' if count != 1 else ''}"
        return "every " + str(timedelta(seconds=interval / 10_000_000))
    time = trigger.get("TimeOfDayTicks")
    if kind in ("DailyTrigger", "WeeklyTrigger") and isinstance(time, int) and 0 <= time < 864_000_000_000:
        day = "daily" if kind == "DailyTrigger" else trigger.get("DayOfWeek")
        if isinstance(day, str) and day:
            return f"{day} at {timedelta(seconds=time / 10_000_000)}"
    # Keep event names and unfamiliar trigger types visible as the server sent them.
    return json.dumps(trigger, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("server", help="Server URL, including its base path if configured")
    server = urlsplit(parser.parse_args().server)
    if (server.scheme not in ("http", "https") or not server.hostname
            or server.username is not None or server.query or server.fragment):
        parser.error("Use an http(s) server URL without credentials, query or fragment.")
    port = server.port or (443 if server.scheme == "https" else 80)
    key = getpass("Server API key: ").strip()
    if not key or not key.isascii() or not key.isalnum():
        parser.exit(1, "Expected an alphanumeric server API key.\n")
    connection_type = HTTPSConnection if server.scheme == "https" else HTTPConnection
    connection = connection_type(server.hostname, port, timeout=15)
    headers = {"Authorization": 'MediaBrowser Client="Library report", Device="CLI", '
               f'DeviceId="library-report", Version="1", Token="{key}"'}
    base_path = server.path.rstrip("/")
    try:
        folders = get_rows(connection, base_path, "/Library/VirtualFolders", headers)
        tasks = get_rows(connection, base_path, "/ScheduledTasks", headers)
    finally:
        connection.close()

    print("Libraries")
    if not folders:
        print("  No libraries configured")
    for folder in folders:
        print(f'{folder.get("Name") or "Unnamed library"} ({", ".join(folder.get("Locations") or [])})')
        options = folder.get("LibraryOptions") or {}
        for field, label in OPTIONS.items():
            value = options.get(field)
            if isinstance(value, bool):
                print(f'  {label}: {"on" if value else "off"}')

    print("\nServer-wide tasks")
    if not tasks:
        print("  No tasks reported")
    for task in tasks:
        triggers = task.get("Triggers")
        schedule = "schedule unavailable" if triggers is None else (
            " | ".join(map(describe_trigger, triggers)) or "no automatic triggers")
        print(f'  {task.get("Name") or task.get("Key") or "Unnamed task"}: {schedule}')


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        main()
    except (OSError, HTTPException, ValueError) as error:
        raise SystemExit(f"Could not read the scan settings: {error}")
