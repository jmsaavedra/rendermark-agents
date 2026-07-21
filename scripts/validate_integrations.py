#!/usr/bin/env python3

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import yaml


ROOT = Path(__file__).resolve().parents[1]
HOSTED_MCP_URL = "https://mcp.rendermark.app/mcp"
OAUTH_RESOURCE_URL = "https://mcp.rendermark.app/.well-known/oauth-protected-resource"
OAUTH_SERVER_URL = "https://rendermark.app/.well-known/oauth-authorization-server"
STANDALONE_SKILL = ROOT / "skills" / "rendermark"
BUNDLED_SKILL = ROOT / "plugins" / "rendermark" / "skills" / "rendermark"
PLUGIN_DIR = ROOT / "plugins" / "rendermark"
MAX_PORTABLE_SKILL_DESCRIPTION_LENGTH = 200


class ValidationError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def load_json(path: Path) -> dict:
    require(path.is_file(), f"Missing JSON file: {path.relative_to(ROOT)}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc
    require(isinstance(value, dict), f"Expected an object in {path.relative_to(ROOT)}")
    return value


def load_yaml(path: Path) -> dict:
    require(path.is_file(), f"Missing YAML file: {path.relative_to(ROOT)}")
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ValidationError(f"Invalid YAML in {path.relative_to(ROOT)}: {exc}") from exc
    require(isinstance(value, dict), f"Expected a mapping in {path.relative_to(ROOT)}")
    return value


def validate_skill(skill_dir: Path) -> None:
    skill_path = skill_dir / "SKILL.md"
    require(skill_path.is_file(), f"Missing skill file: {skill_path.relative_to(ROOT)}")
    text = skill_path.read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    require(match is not None, f"Invalid frontmatter in {skill_path.relative_to(ROOT)}")

    try:
        metadata = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ValidationError(f"Invalid frontmatter YAML in {skill_path.relative_to(ROOT)}: {exc}") from exc

    require(isinstance(metadata, dict), f"Frontmatter must be a mapping in {skill_path.relative_to(ROOT)}")
    require(
        set(metadata) == {"name", "description"},
        f"Skill frontmatter must contain only name and description in {skill_path.relative_to(ROOT)}",
    )
    name = metadata.get("name")
    description = metadata.get("description")
    require(isinstance(name, str), f"Skill name must be a string in {skill_path.relative_to(ROOT)}")
    require(name == skill_dir.name, f"Skill name must match its folder in {skill_path.relative_to(ROOT)}")
    require(bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)), f"Invalid skill name: {name}")
    require(
        isinstance(description, str) and 1 <= len(description) <= MAX_PORTABLE_SKILL_DESCRIPTION_LENGTH,
        f"Skill description must contain 1-{MAX_PORTABLE_SKILL_DESCRIPTION_LENGTH} characters "
        f"for hosted-provider compatibility in {skill_path.relative_to(ROOT)}",
    )

    openai = load_yaml(skill_dir / "agents" / "openai.yaml")
    tools = openai.get("dependencies", {}).get("tools", [])
    require(isinstance(tools, list), "Skill tool dependencies must be a list")
    dependency = next(
        (item for item in tools if isinstance(item, dict) and item.get("value") == "rendermark"),
        None,
    )
    require(
        dependency is not None,
        f"Missing RenderMark tool dependency in {(skill_dir / 'agents/openai.yaml').relative_to(ROOT)}",
    )
    require(dependency.get("type") == "mcp", "RenderMark skill dependency must use MCP")
    require(dependency.get("transport") == "streamable_http", "RenderMark skill dependency must use Streamable HTTP")
    require(dependency.get("url") == HOSTED_MCP_URL, "RenderMark skill dependency has the wrong hosted URL")


def directory_snapshot(directory: Path) -> dict[Path, bytes]:
    return {
        path.relative_to(directory): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file()
    }


def validate_skill_parity() -> None:
    standalone = directory_snapshot(STANDALONE_SKILL)
    bundled = directory_snapshot(BUNDLED_SKILL)
    require(standalone.keys() == bundled.keys(), "Standalone and plugin-bundled skill files differ")
    changed = [path for path in standalone if standalone[path] != bundled[path]]
    require(not changed, f"Standalone and plugin-bundled skills differ: {', '.join(map(str, changed))}")


def validate_plugin() -> None:
    manifest = load_json(PLUGIN_DIR / ".codex-plugin" / "plugin.json")
    require(manifest.get("name") == PLUGIN_DIR.name, "Plugin name must match its folder")
    require(bool(re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", "")))), "Plugin version must use semantic versioning")
    require(manifest.get("skills") == "./skills/", "Plugin must point to ./skills/")
    require(manifest.get("mcpServers") == "./.mcp.json", "Plugin must point to ./.mcp.json")

    mcp = load_json(PLUGIN_DIR / ".mcp.json")
    server = mcp.get("mcpServers", {}).get("rendermark", {})
    require(server.get("type") == "http", "Plugin MCP server must use HTTP transport")
    require(server.get("url") == HOSTED_MCP_URL, "Plugin MCP server has the wrong hosted URL")

    marketplace = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    plugins = marketplace.get("plugins", [])
    require(isinstance(plugins, list), "Marketplace plugins must be a list")
    entry = next(
        (item for item in plugins if isinstance(item, dict) and item.get("name") == "rendermark"),
        None,
    )
    require(entry is not None, "Marketplace is missing the RenderMark plugin")
    require(entry.get("source", {}).get("path") == "./plugins/rendermark", "Marketplace plugin path is incorrect")
    require(entry.get("policy", {}).get("installation") == "AVAILABLE", "Marketplace installation policy must be AVAILABLE")
    require(entry.get("policy", {}).get("authentication") == "ON_INSTALL", "Marketplace authentication policy must be ON_INSTALL")


def validate_public_content() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for expected in (HOSTED_MCP_URL, "@rendermark/mcp-server", "skills/rendermark"):
        require(expected in readme, f"README is missing required public reference: {expected}")

    key_pattern = re.compile(r"rm_live_[A-Za-z0-9_-]+")
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for key in key_pattern.findall(text):
            require(key == "rm_live_xxx", f"Potential live RenderMark key in {path.relative_to(ROOT)}")


def request_for(url: str) -> Request:
    return Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "rendermark-agents-validator"},
    )


def fetch_json(url: str) -> dict:
    request = request_for(url)
    try:
        with urlopen(request, timeout=15) as response:
            value = json.load(response)
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Could not read {url}: {exc}") from exc
    require(isinstance(value, dict), f"Expected a JSON object from {url}")
    return value


def validate_hosted_mcp() -> None:
    request = request_for(HOSTED_MCP_URL)
    try:
        with urlopen(request, timeout=15) as response:
            raise ValidationError(f"Expected 401 from hosted MCP endpoint, received {response.status}")
    except HTTPError as exc:
        require(exc.code == 401, f"Expected 401 from hosted MCP endpoint, received {exc.code}")
        authenticate = exc.headers.get("WWW-Authenticate", "")
        require(OAUTH_RESOURCE_URL in authenticate, "Hosted MCP response is missing OAuth resource metadata")
        require('scope="mcp:tools"' in authenticate, "Hosted MCP response is missing the mcp:tools scope")
    except (URLError, TimeoutError) as exc:
        raise ValidationError(f"Could not reach hosted MCP endpoint: {exc}") from exc

    resource = fetch_json(OAUTH_RESOURCE_URL)
    require(resource.get("resource") == HOSTED_MCP_URL, "OAuth resource metadata has the wrong resource URL")
    require(
        "https://rendermark.app" in (resource.get("authorization_servers") or []),
        "OAuth resource metadata is missing the authorization server",
    )
    require(
        "mcp:tools" in (resource.get("scopes_supported") or []),
        "OAuth resource metadata is missing mcp:tools",
    )

    server = fetch_json(OAUTH_SERVER_URL)
    require(
        server.get("authorization_endpoint") == "https://rendermark.app/oauth/authorize",
        "OAuth authorization endpoint is incorrect",
    )
    require(
        server.get("token_endpoint") == "https://rendermark.app/oauth/token",
        "OAuth token endpoint is incorrect",
    )
    require(
        "S256" in (server.get("code_challenge_methods_supported") or []),
        "OAuth server must advertise S256 PKCE",
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate public RenderMark agent integration assets",
    )
    parser.add_argument(
        "--online",
        action="store_true",
        help="also verify the hosted MCP and OAuth endpoints",
    )
    args = parser.parse_args()

    try:
        validate_skill(STANDALONE_SKILL)
        validate_skill(BUNDLED_SKILL)
        validate_skill_parity()
        validate_plugin()
        validate_public_content()
        if args.online:
            validate_hosted_mcp()
    except ValidationError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    scope = "assets and hosted MCP" if args.online else "assets"
    print(f"RenderMark integration {scope} validated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
