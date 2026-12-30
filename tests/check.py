"""Run with Python 3.9+ and PyYAML. No network or client installation required."""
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
