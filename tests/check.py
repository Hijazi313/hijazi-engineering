"""Run with Python 3.9+ and PyYAML. No network or client installation required."""
import argparse
from datetime import date
import json
import re
import subprocess
from pathlib import Path

import yaml

root = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


core_routes = {
    "product-feature-planning": {"rules", "research", "impact", "recovery", "handoff"},
    "task-spec-shaper": {"task-templates", "security-and-privacy", "accessibility"},
    "spec-driven-delivery": {"discovery", "phases", "verification", "coordination", "prompts"},
}


def check_skill(skill):
    source = skill / "SKILL.md"
    start, header, body = source.read_text(encoding="utf-8").split("---\n", 2)
    data = yaml.safe_load(header)
    check(not start and body.strip(), "Missing frontmatter or instructions")
    check(data["name"] == skill.name, "Folder must match skill name")
    check(len(skill.name) <= 64 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", skill.name), "Invalid name")
    check(0 < len(data["description"].strip()) <= 1024, "Invalid description")
    ui = yaml.safe_load((skill / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    check(all(ui[key].strip() for key in ("display_name", "short_description", "default_prompt")), "Missing UI fields")
    check("$" + skill.name in ui["default_prompt"], "Wrong invocation")
    metadata = data["metadata"]
    for key in ("version", "author", "created_at", "updated_at", "repository", "tags"):
        check(isinstance(metadata.get(key), str) and metadata[key].strip(), f"Missing string metadata: {key}")
    check(re.fullmatch(r"\d+\.\d+\.\d+", metadata["version"]), "Invalid skill version")
    check(date.fromisoformat(metadata["created_at"]) <= date.fromisoformat(metadata["updated_at"]), "Invalid date order")
    # Require one direct, conditional route per file. This checks packaging, not model behavior.
    routes = re.findall(r"^\| \[[^\]]+\]\(((?:references|templates)/[a-z-]+\.md)\) \| ([^|]+) \|$", body, re.M)
    paths = [path for path, trigger in routes if trigger.strip()]
    files = {p.relative_to(skill).as_posix() for folder in ("references", "templates")
             for p in (skill / folder).rglob("*.md")}
    required = core_routes.get(skill.name, set())
    check({f"references/{name}.md" for name in required} <= set(paths), "Missing core route")
    if skill.name == "spec-driven-delivery":
        templates = {"module", "feature-spec", "phase-tracker", "integration", "collaboration", "decisions"}
        check({f"templates/{name}.md" for name in templates} <= set(paths), "Missing delivery template")
    check(set(paths) == files and len(paths) == len(files), "Broken, duplicate or orphaned reference")
    for path in paths:
        guidance = (skill / path).read_text(encoding="utf-8")
        check("**Load when**" in guidance and "Skip " in guidance, path)
        check(not re.search(r"\]\((?:references/|templates/|\.\./)", guidance), "Nested route: " + path)
    check(len(source.read_text(encoding="utf-8").split()) <= 500, "Keep entry file under 500 words")
    print(f"PASS: {len(paths)} conditional routes, all routed files reachable")


plugins = {p.name: p for p in (root / "plugins").iterdir() if p.is_dir()}
product = plugins["product-engineering"]
for name in core_routes:
    check((product / "skills" / name / "SKILL.md").is_file(), f"Missing {name}")

seen = set()
for plugin in plugins.values():
    manifest = read_json(plugin / "plugin.json")
    check(manifest["name"] == plugin.name and manifest["description"], plugin)
    check(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), plugin)
    check((plugin / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes(), plugin)
    skills = [p for p in (plugin / "skills").iterdir() if p.is_dir()]
    check(skills and set(plugin.rglob("SKILL.md")) == {p / "SKILL.md" for p in skills}, plugin)
    for skill in skills:
        check(skill.name not in seen, f"Duplicate skill {skill.name}")
        seen.add(skill.name)
        check_skill(skill)

# Antigravity installs the repository root as one plugin.
antigravity = read_json(root / ".antigravity-plugin/plugin.json")
expected = {**read_json(product / "plugin.json"), "skills": f"./{product.relative_to(root).as_posix()}/skills"}
check(antigravity == expected, "Antigravity manifest must match Product Engineering and its skills path")

for directory in (".claude-plugin", ".cursor-plugin", ".agents/plugins"):
    market = read_json(root / directory / "marketplace.json")
    check(market["name"] == "hijazi-engineering", directory)
    check(sorted(e["name"] for e in market["plugins"]) == sorted(plugins), directory)
    for entry in market["plugins"]:
        plugin = plugins[entry["name"]]
        location = entry["source"]
        if directory == ".agents/plugins":
            check(location["source"] == "local", directory)
            location = location["path"]
        else:
            check(market["owner"]["name"], directory)
            check(read_json(plugin / directory / "plugin.json") == read_json(plugin / "plugin.json"), directory)
        check((root / location).resolve() == plugin, directory)
print(f"PASS: {len(plugins)} plugin(s), {len(seen)} skills, three marketplaces")

records = sorted((root / "GOTCHA").rglob("*.md"))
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
for doc in [root / "AGENTS.md", root / "README.md", root / "CONTRIBUTING.md", root / "CHANGELOG.md", *(root / "evals").rglob("*.md"), *records]:
    for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if "://" not in target:
            check((doc.parent / target.split("#")[0]).exists(), f"Broken link in {doc}: {target}")
print(f"PASS: metadata, {len(records)} GOTCHA records and local document paths")

def git(*args):
    return subprocess.check_output(["git", *args], cwd=root).decode("utf-8")


def package_version(path, contents):
    if path.name == "plugin.json":
        return json.loads(contents)["version"]
    header = contents.split("---\n", 2)[1]
    return yaml.safe_load(header)["metadata"]["version"]


def check_release(base):
    """Compare the working tree, including new files, with a committed baseline."""
    commit = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip()
    previous = set(git("ls-tree", "-r", "--name-only", "-z", commit, "--", "plugins").split("\0"))
    changed = git("diff", "--name-only", "--no-renames", "-z", commit, "--", "plugins")
    added = git("ls-files", "--others", "--exclude-standard", "-z", "--", "plugins")
    manifests = set()
    for filename in (changed + added).split("\0"):
        if not filename:
            continue
        path = Path(filename)
        if len(path.parts) < 3:
            continue
        plugin = Path(*path.parts[:2])
        manifests.add(plugin / "plugin.json")
        if len(path.parts) >= 5 and path.parts[2] == "skills":
            manifests.add(Path(*path.parts[:4]) / "SKILL.md")

    for path in sorted(manifests):
        # Added and removed packages have no pair of versions to compare.
        if path.as_posix() not in previous or not (root / path).is_file():
            continue
        before = package_version(path, git("show", f"{commit}:{path.as_posix()}"))
        after = package_version(path, (root / path).read_text(encoding="utf-8"))
        check(tuple(map(int, after.split("."))) > tuple(map(int, before.split("."))),
              f"{path} must advance beyond {before}")
    if manifests:
        changes = git("diff", "--name-only", commit, "--", "CHANGELOG.md")
        check(changes.strip(), "Record package changes in CHANGELOG.md")
    print(f"PASS: release comparison with {commit[:10]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Git revision to compare with the working tree")
    args = parser.parse_args()
    if args.base:
        check_release(args.base)
