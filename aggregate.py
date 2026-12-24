#!/usr/bin/env python3
"""Aggregate Chinese Aidoku source indexes and mirror their assets."""

import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin


SOURCES = [
    ("suiyuran", "https://raw.githubusercontent.com/suiyuran/aidoku-zh-sources/main/public/"),
    ("WhisperKit", "https://raw.githubusercontent.com/WhisperKit/zh-sources/gh-pages/"),
    ("geniusgordon", "https://raw.githubusercontent.com/geniusgordon/aidoku-community-sources/gh-pages/"),
    ("Skittyblock", "https://raw.githubusercontent.com/Skittyblock/aidoku-community-sources/gh-pages/"),
    ("beerpiss", "https://raw.githubusercontent.com/beerpiss/aidoku-ln-sources/gh-pages/"),
]
RETRIES = 2
TIMEOUT = 15
USER_AGENT = "Mozilla/5.0 (compatible; AidokuSourcesAggregator/1.0)"
ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public"
FIELDS = ("id", "name", "file", "icon", "lang", "version", "nsfw", "minAppVersion")


def fetch(url):
    last_error = None
    for attempt in range(RETRIES + 1):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                data = response.read()
            if not data:
                raise ValueError("empty response")
            return data
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
            last_error = error
            if attempt < RETRIES:
                time.sleep(attempt + 1)
    raise RuntimeError(f"{url}: {last_error}")


def version_key(version):
    parts = re.findall(r"\d+|[A-Za-z]+", str(version))
    return tuple((0, int(part)) if part.isdigit() else (1, part.lower()) for part in parts)


def safe_name(value):
    name = Path(str(value)).name
    if name in ("", ".", ".."):
        raise ValueError(f"invalid asset filename: {value!r}")
    return name


def fetch_asset(base_url, value, field):
    """Fetch an asset, accounting for the conventional sources/icons layout."""
    filename = safe_name(value)
    paths = [filename, f"{field == 'file' and 'sources' or 'icons'}/{filename}"]
    last_error = None
    for path in paths:
        try:
            return filename, fetch(urljoin(base_url, path))
        except Exception as error:
            last_error = error
    raise RuntimeError(f"{filename}: {last_error}")


def main():
    PUBLIC.mkdir(parents=True, exist_ok=True)
    previous = []
    index_path = PUBLIC / "index.json"
    if index_path.exists():
        try:
            previous = json.loads(index_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            previous = []

    stats = {}
    candidates = []
    failures = []
    for priority, (source, base_url) in enumerate(SOURCES):
        try:
            # Aidoku fetches index.min.json; upstream may update it ahead of
            # index.json (suiyuran did), so prefer it and fall back.
            try:
                entries = json.loads(fetch(urljoin(base_url, "index.min.json")))
            except Exception:
                entries = json.loads(fetch(urljoin(base_url, "index.json")))
            if not isinstance(entries, list):
                raise ValueError("index is not a JSON array")
        except Exception as error:
            stats[source] = {"total": 0, "zh": 0, "error": str(error)}
            failures.append((source, "index.min.json/index.json", str(error)))
            continue
        zh_entries = [entry for entry in entries if isinstance(entry, dict) and entry.get("lang") == "zh"]
        stats[source] = {"total": len(entries), "zh": len(zh_entries)}
        for entry in zh_entries:
            candidates.append({"entry": entry, "source": source, "base": base_url, "priority": priority})

    chosen = {}
    conflicts = []
    for candidate in candidates:
        entry = candidate["entry"]
        identity = entry.get("id")
        if identity is None:
            failures.append((candidate["source"], "<entry>", "missing id; entry skipped"))
            continue
        old = chosen.get(identity)
        if old is None:
            chosen[identity] = candidate
            continue
        candidate_key = (version_key(entry.get("version", "")), -candidate["priority"])
        old_entry = old["entry"]
        old_key = (version_key(old_entry.get("version", "")), -old["priority"])
        if candidate_key > old_key:
            winner, loser = candidate, old
            chosen[identity] = candidate
        else:
            winner, loser = old, candidate
        conflicts.append((identity, winner["source"], winner["entry"].get("version", ""), loser["source"], loser["entry"].get("version", "")))

    # Retire assets referenced by the previous generated index before rebuilding it.
    retained_names = set()
    for entry in previous if isinstance(previous, list) else []:
        if isinstance(entry, dict):
            for key in ("file", "icon"):
                if isinstance(entry.get(key), str):
                    retained_names.add(Path(entry[key]).name)

    used_content = {}
    merged = []
    asset_failures = []
    asset_jobs = []
    for candidate in chosen.values():
        original = candidate["entry"]
        for field in ("file", "icon"):
            asset_jobs.append((candidate, field, original.get(field)))

    downloaded = {}
    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {
            executor.submit(fetch_asset, candidate["base"], value, field): (candidate, field)
            for candidate, field, value in asset_jobs
            if value is not None
        }
        for future, (candidate, field) in futures.items():
            try:
                downloaded[(id(candidate), field)] = future.result()
            except Exception as error:
                asset_failures.append((candidate["source"], candidate["entry"].get("id", "?"), field, str(error)))

    for candidate in chosen.values():
        original = candidate["entry"]
        result = {key: original[key] for key in FIELDS if key in original}
        valid = True
        for field in ("file", "icon"):
            try:
                filename, data = downloaded[(id(candidate), field)]
                content_hash = hashlib.sha256(data).hexdigest()
                desired = filename
                if desired in used_content and used_content[desired] != content_hash:
                    stem = Path(filename).stem
                    suffix = Path(filename).suffix
                    desired = f"{stem}-{candidate['source']}{suffix}"
                    if desired in used_content and used_content[desired] != content_hash:
                        desired = f"{stem}-{candidate['source']}-{content_hash[:10]}{suffix}"
                while desired in used_content and used_content[desired] != content_hash:
                    stem = Path(filename).stem
                    suffix = Path(filename).suffix
                    desired = f"{stem}-{content_hash[:10]}{suffix}"
                # Aidoku resolves file -> sources/<file>, icon -> icons/<icon>.
                asset_dir = PUBLIC / ("sources" if field == "file" else "icons")
                asset_dir.mkdir(parents=True, exist_ok=True)
                (asset_dir / desired).write_bytes(data)
                used_content[desired] = content_hash
                result[field] = desired
            except Exception as error:
                if not any(item[:3] == (candidate["source"], original.get("id", "?"), field) for item in asset_failures):
                    asset_failures.append((candidate["source"], original.get("id", "?"), field, str(error)))
                if field == "file":
                    valid = False
        if valid:
            merged.append(result)

    current_names = set(used_content)
    for stale_name in retained_names - current_names:
        for stale_path in (PUBLIC / stale_name, PUBLIC / "sources" / stale_name, PUBLIC / "icons" / stale_name):
            if stale_path.is_file():
                stale_path.unlink()

    merged.sort(key=lambda item: str(item.get("name", "")).casefold())
    index_path.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Aidoku actually fetches index.min.json; without it adding the list fails.
    (PUBLIC / "index.min.json").write_text(
        json.dumps(merged, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
    )

    lines = ["# Aggregation report", "", "## Sources", "", "| Source | Total | Chinese | Status |", "|---|---:|---:|---|"]
    for source, _ in SOURCES:
        stat = stats.get(source, {"total": 0, "zh": 0})
        status = stat.get("error", "OK").replace("|", "\\|")
        lines.append(f"| {source} | {stat['total']} | {stat['zh']} | {status} |")
    lines += ["", "## Dedupe conflicts", "", "| ID | Kept source | Kept version | Dropped source | Dropped version |", "|---|---|---|---|---|"]
    if conflicts:
        lines.extend(f"| {identity} | {kept_source} | {kept_version} | {dropped_source} | {dropped_version} |" for identity, kept_source, kept_version, dropped_source, dropped_version in conflicts)
    else:
        lines.append("| _None_ |  |  |  |  |")
    lines += ["", f"## Final count", "", f"{len(merged)} entries.", "", "## Download failures", ""]
    if failures or asset_failures:
        lines.extend(f"- `{source}` `{name}`: {message}" for source, name, message in failures)
        lines.extend(f"- `{source}` id `{identity}` `{field}`: {message}" for source, identity, field, message in asset_failures)
    else:
        lines.append("None.")
    (ROOT / "AGGREGATION-REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Aggregated {len(merged)} Chinese sources from {sum(stat['zh'] for stat in stats.values())} candidates.")
    print(f"Recorded {len(conflicts)} dedupe conflicts and {len(failures) + len(asset_failures)} download failures.")
    print(f"Wrote {index_path}, {PUBLIC / 'index.min.json'} and {ROOT / 'AGGREGATION-REPORT.md'}.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
