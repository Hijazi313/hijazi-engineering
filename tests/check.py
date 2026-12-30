"""Run with Python 3.9+ and PyYAML. No network or client installation required."""
from datetime import date
import json
import re
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]
plugin = root / "plugins/planning"
skill = plugin / "skills/product-feature-planning"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


source = skill / "SKILL.md"
check(list((root / "plugins").rglob("SKILL.md")) == [source], "Expected one shared skill")
start, header, body = source.read_text(encoding="utf-8").split("---\n", 2)
data = yaml.safe_load(header)
check(not start and body.strip(), "Missing frontmatter or instructions")
check(data["name"] == skill.name, "Folder must match skill name")
check(len(skill.name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", skill.name), "Invalid name")
check(0 < len(data["description"].strip()) <= 1024, "Invalid description")
ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
check(all(ui[key].strip() for key in ("display_name", "short_description", "default_prompt")), "Missing UI fields")
check("$" + skill.name in ui["default_prompt"], "Wrong invocation")
manifest = read_json(plugin / "plugin.json")
check(manifest["name"] == plugin.name and manifest["description"], "Invalid plugin identity")
check(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Invalid version")
metadata = data["metadata"]
for key in ("version", "author", "created_at", "updated_at", "repository", "tags"):
    check(isinstance(metadata.get(key), str) and metadata[key].strip(), f"Missing string metadata: {key}")
check(metadata["version"] == manifest["version"], "Skill and plugin versions differ")
check(metadata["author"] == manifest["author"]["name"], "Author mismatch")
check(date.fromisoformat(metadata["created_at"]) <= date.fromisoformat(metadata["updated_at"]), "Invalid date order")
for directory in (".claude-plugin", ".cursor-plugin", ".agents/plugins"):
    market = read_json(root / directory / "marketplace.json")
    check(market["name"] == "hijazi-planning", directory)
    entry, = market["plugins"]
    check(entry["name"] == manifest["name"], directory)
    location = entry["source"]
    if directory == ".agents/plugins":
        check(location["source"] == "local", directory)
        location = location["path"]
    else:
        check(market["owner"]["name"], directory)
        check(read_json(plugin / directory / "plugin.json") == manifest, directory)
    check((root / location).resolve() == plugin, directory)
print("PASS: shared skill, Codex UI, three plugin manifests and marketplace paths")

# Require one direct, conditional route per file. This checks packaging, not model behavior.
routes = re.findall(r"^\| \[[^\]]+\]\((references/[a-z-]+\.md)\) \| ([^|]+) \|$", body, re.M)
paths = [path for path, trigger in routes if trigger.strip()]
files = {p.relative_to(skill).as_posix() for p in (skill / "references").rglob("*.md")}
required = {"rules", "research", "impact", "recovery", "handoff"}
check(required <= {Path(p).stem for p in paths}, "Missing core route")
check(set(paths) == files and len(paths) == len(files), "Broken, duplicate or orphaned reference")
for path in paths:
    guidance = (skill / path).read_text(encoding="utf-8")
    check("**Load when**" in guidance and "Skip " in guidance, path)
    check("](references/" not in guidance and "](../" not in guidance, "Nested route: " + path)
check(len(source.read_text(encoding="utf-8").split()) <= 500, "Keep entry file under 500 words")
print(f"PASS: {len(paths)} conditional routes, all references reachable")

records = sorted((root / "GOTCHA").glob("*.md"))
ids = set()
for record in records:
    prefix, header, details = record.read_text(encoding="utf-8").split("---\n", 2)
    item = yaml.safe_load(header)
    check(not prefix and re.fullmatch(r"[0-9]{3}-[a-z0-9]+(-[a-z0-9]+)*", record.stem), record)
    check(item["id"] == record.stem[:3] and item["id"] not in ids, "Invalid or duplicate GOTCHA ID")
    ids.add(item["id"])
    date.fromisoformat(item["recorded_at"])
    check(item["status"] in {"open", "pending-verification", "verified", "deferred"}, record)
    check(item["severity"] in {"low", "medium", "high"}, record)
    check(item["category"] in {"activation", "routing", "reasoning", "output", "packaging"}, record)
    check(item["client"] and item["affected_version"], record)
    for label in ("Trigger", "Expected", "Observed", "Evidence", "Impact", "Hypothesis", "Change", "Verification"):
        check(f"**{label}**" in details, f"{record} missing {label}")
for doc in [root / "README.md", root / "CONTRIBUTING.md", root / "evals/scenarios.md", *records]:
    for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if "://" not in target:
            check((doc.parent / target.split("#")[0]).exists(), f"Broken link in {doc}: {target}")
print(f"PASS: metadata, {len(records)} GOTCHA records and local document paths")
