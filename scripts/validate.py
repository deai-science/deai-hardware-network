"""Validate the published JSON fixtures and links without contacting the lab."""

import copy
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = {
    "node": "node-manifest",
    "capability": "capability",
    "job": "benchmark-job",
    "evidence": "execution-receipt",
    "agent-profile": "agent-registration",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_contracts():
    schemas = {name: read_json(ROOT / "schemas" / f"{name}.schema.json") for name in EXAMPLES}
    registry = Registry().with_resources(
        (schema["$id"], Resource.from_contents(schema)) for schema in schemas.values()
    )
    checker = FormatChecker()
    require({"date-time", "uri"} <= checker.checkers.keys(), "Install the format validation dependencies")
    validators = {}
    fixtures = {}
    for name, schema in schemas.items():
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, registry=registry, format_checker=checker)
        fixture = read_json(ROOT / "examples" / f"{EXAMPLES[name]}.example.json")
        require(fixture.get("synthetic") is True, f"{name} fixture must be synthetic")
        validator.validate(fixture)
        validators[name] = validator
        fixtures[name] = fixture

    node, cap, job, receipt = (fixtures[name] for name in ("node", "capability", "job", "evidence"))
    require(node["capabilities"] == [cap], "Node and capability fixtures disagree")
    require(job["capability"] == {"id": cap["capabilityId"], "version": cap["version"]}, "Job capability mismatch")
    require(job["requestedRuntimeSeconds"] <= cap["limits"]["maximumRuntimeSeconds"], "Job exceeds recipe duration")
    require(job["artifact"]["bytes"] <= cap["limits"]["maximumArtifactBytes"], "Job exceeds artifact limit")
    require(job["recipe"] == cap["recipe"] == receipt["recipe"], "Recipe mismatch")
    require(job["jobId"] == receipt["jobId"] and node["nodeId"] == receipt["nodeId"], "Receipt linkage mismatch")
    require(job["capability"] == receipt["capability"] and job["artifact"]["sha256"] == receipt["firmwareSha256"], "Receipt scope mismatch")
    require(datetime.fromisoformat(receipt["observedFrom"]) <= datetime.fromisoformat(receipt["observedUntil"]), "Timestamps out of order")

    negatives = [
        ("capability", {"status": "validated"}),
        ("job", {"artifact": {"sha256": "bad", "bytes": 1024}}),
        ("evidence", {"evidenceLevel": "L2"}),
        ("evidence", {"observedFrom": "2000-02-31T00:00:00Z"}),
        ("agent-profile", {"mcpUrl": "https://bad host/mcp"}),
    ]
    for name, changes in negatives:
        require(not validators[name].is_valid(fixtures[name] | changes), f"{name} accepted {changes}")
    instrumented = copy.deepcopy(receipt)
    instrumented["evidenceLevel"] = "L2"
    instrumented["artifacts"].append({"kind": "measurement", "sha256": "d" * 64})
    instrumented["measurements"] = [{"instrumentId": "synthetic-meter", "calibrationId": "synthetic-cal",
                                     "property": "current", "unit": "A", "value": 0.1,
                                     "uncertainty": 0.01, "sampleCount": 10}]
    validators["evidence"].validate(instrumented)
    for level in ("L3", "L4"):
        require(not validators["evidence"].is_valid(instrumented | {"evidenceLevel": level}), f"{level} needs corroboration")


def validate_links():
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    markdown = [ROOT / path for path in paths if path.endswith(".md")]
    for path in markdown:
        content = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)\s]+)\)", content):
            location = urlsplit(target)
            if location.scheme or not location.path:
                continue
            destination = (path.parent / unquote(location.path)).resolve()
            require(destination.is_relative_to(ROOT) and destination.exists(), f"{path.relative_to(ROOT)} links to {target}")
    return len(markdown)


if __name__ == "__main__":
    validate_contracts()
    count = validate_links()
    print(f"Verified 5 draft schemas, 5 synthetic examples, 7 negative cases and local links in {count} Markdown files.")
