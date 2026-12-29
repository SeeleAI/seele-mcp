"""Build only the public directory files. Never zip the checkout."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent
plugin = root / "plugin"
origin = "https://openapi.seeles.ai"
config = json.loads((plugin / ".mcp.json").read_text())
server = config["mcpServers"]["seele"]
if config != {"mcpServers": {"seele": server}} or set(server) != {"url", "extensions"}:
    raise ValueError("Only the public Seele server is allowed")
if set(server["extensions"]) != {"com.openai"} or set(server["extensions"]["com.openai"]) != {"auth"}:
    raise ValueError("Unexpected MCP extension")
auth = server["extensions"]["com.openai"]["auth"]
if set(auth) != {"authorizationUrl", "tokenUrl", "registrationUrl", "type", "client", "baseScopes"}:
    raise ValueError("Unexpected OAuth fields")
if auth["client"] != {"mode": "dcr"} or auth["baseScopes"] != [
    "chatgpt:read", "chatgpt:stop", "offline_access",
]:
    raise ValueError("Check the OAuth client and scopes")
if server["url"] != origin + "/mcp/chatgpt" or auth["type"] != "oauth":
    raise ValueError("Check the public MCP endpoint and OAuth configuration")
for key, path in [("authorizationUrl", "/authorize"), ("tokenUrl", "/oauth/token"),
                  ("registrationUrl", "/oauth/register")]:
    if auth[key] != origin + path:
        raise ValueError(key)
manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
metadata = manifest["extensions"]["com.openai"]
review = metadata["review"]
if set(review) != {"test_cases", "commerce", "commerce_description"}:
    raise ValueError("Enter private reviewer details and recording in the dashboard")
if review["commerce"] is not False or not review["commerce_description"].strip():
    raise ValueError("Check commerce declaration")
if not metadata["publication"]["release_notes"].strip():
    raise ValueError("Missing release notes")
cases = review["test_cases"]
if len(cases["positive"]) < 5 or len(cases["negative"]) < 3:
    raise ValueError("Missing review scenarios")
tools = set()
for group, fields in [
    ("positive", {"description", "prompt", "tools_triggered", "expected_behavior"}),
    ("negative", {"description", "prompt"}),
]:
    for case in cases[group]:
        if set(case) != fields or not all(value.strip() for value in case.values()):
            raise ValueError("Incomplete or unexpected review case fields")
        if group == "positive":
            tools.update(name.strip() for name in case["tools_triggered"].split(","))
if tools != {"list_projects", "get_project", "get_generation", "stop_project"}:
    raise ValueError("Check directory tool coverage")
dest = root / "dist" / "seele.zip"
dest.parent.mkdir(exist_ok=True)
with ZipFile(dest, "w") as archive:
    for name in (".codex-plugin/plugin.json", ".mcp.json", "logo.png"):
        archive.writestr(ZipInfo(name), (plugin / name).read_bytes(), ZIP_DEFLATED)
print(dest)
