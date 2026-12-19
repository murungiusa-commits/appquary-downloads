#!/usr/bin/env python3
"""Check version.json against the APK files in apks/."""
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
APKS = os.path.join(ROOT, "apks")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def main():
    with open(os.path.join(ROOT, "version.json")) as fh:
        doc = json.load(fh)

    errors = []
    seen = set()
    for app in doc["apps"]:
        for abi, entry in app["files"].items():
            path = os.path.join(APKS, entry["file"])
            seen.add(entry["file"])
            if not os.path.exists(path):
                errors.append(f"missing file: {entry['file']}")
                continue
            size = os.path.getsize(path)
            if size != entry["size"]:
                errors.append(f"{entry['file']}: size {size} != version.json {entry['size']}")
            digest = sha256(path)
            if digest != entry["sha256"].upper():
                errors.append(f"{entry['file']}: sha256 mismatch")
        if app["sha256"].upper() != app["files"]["armeabi-v7a"]["sha256"].upper():
            errors.append(f"{app['id']}: top-level sha256 is not the armeabi-v7a hash")

    on_disk = {f for f in os.listdir(APKS) if f.endswith(".apk")}
    for extra in sorted(on_disk - seen):
        errors.append(f"apk not listed in version.json: {extra}")

    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"version.json OK: {len(doc['apps'])} apps, {len(seen)} APKs")


if __name__ == "__main__":
    main()
