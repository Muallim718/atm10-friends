"""Read recent ATM10 file metadata without downloading any mods."""
import http.client
import json
import os


def candidate(files):
    eligible = (f for f in files if f["modId"] == 925200
                and f["releaseType"] == 1 and f.get("isAvailable")
                and "1.21.1" in f["gameVersions"] and f.get("serverPackFileId"))
    return max(eligible, key=lambda f: f["fileDate"], default=None)


if __name__ == "__main__":
    key = os.getenv("CURSEFORGE_API_KEY")
    if not key:
        raise SystemExit("Set CURSEFORGE_API_KEY privately before running.")
    conn = http.client.HTTPSConnection("api.curseforge.com", timeout=20)
    try:
        conn.request("GET", "/v1/mods/925200/files?gameVersion=1.21.1&pageSize=50",
                     headers={"x-api-key": key, "Accept": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise SystemExit(f"Metadata request failed (HTTP {response.status}).")
        match = candidate(json.load(response)["data"])
        if not match:
            raise SystemExit("No paired release found in this page.")
        print(match["fileName"], "Server file ID", match["serverPackFileId"])
    finally:
        conn.close()