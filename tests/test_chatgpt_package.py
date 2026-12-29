"""Verify the public directory package without contacting a live account."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


class ChatGPTDirectory(unittest.TestCase):
    def test_package_targets_only_the_oauth_directory_endpoint(self):
        source = Path(__file__).resolve().parents[1] / "chatgpt"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(source / "plugin", root / "plugin")
            shutil.copyfile(source / "package.py", root / "package.py")
            (root / "plugin" / ".env").write_text("private")
            subprocess.run([sys.executable, "package.py"], cwd=root, check=True, capture_output=True)
            with ZipFile(root / "dist" / "seele.zip") as archive:
                self.assertCountEqual(archive.namelist(), [
                    ".codex-plugin/plugin.json", ".mcp.json", "logo.png",
                ])
                manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
                self.assertEqual(manifest["mcpServers"], "./.mcp.json")
                servers = json.loads(archive.read(".mcp.json"))["mcpServers"]
                self.assertEqual(list(servers), ["seele"])
                server = servers["seele"]
                self.assertEqual(set(server), {"url", "extensions"})
                self.assertEqual(server["url"], "https://openapi.seeles.ai/mcp/chatgpt")
                auth = server["extensions"]["com.openai"]["auth"]
                self.assertEqual(auth["type"], "oauth")
                self.assertEqual(auth["client"], {"mode": "dcr"})
                self.assertEqual(auth["baseScopes"], ["chatgpt:read", "chatgpt:stop", "offline_access"])
                self.assertEqual(archive.read("logo.png")[:8], b"\x89PNG\r\n\x1a\n")
                listing = manifest["interface"]
                self.assertEqual(listing["websiteURL"], "https://www.seeles.ai/mcp/chatgpt")
                self.assertEqual(listing["supportURL"], listing["websiteURL"] + "#support")
                self.assertEqual(manifest["homepage"], listing["websiteURL"])
                metadata = manifest["extensions"]["com.openai"]
                self.assertIn(manifest["version"], metadata["publication"]["release_notes"])
                self.assertIs(metadata["review"]["commerce"], False)

    def test_rejects_private_fields_and_missing_coverage(self):
        source = Path(__file__).resolve().parents[1] / "chatgpt"
        for mutation in ("headers", "secret", "credentials", "coverage", "empty"):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                shutil.copytree(source / "plugin", root / "plugin")
                shutil.copyfile(source / "package.py", root / "package.py")
                config = root / "plugin/.mcp.json"
                manifest = root / "plugin/.codex-plugin/plugin.json"
                data = json.loads(config.read_text())
                server = data["mcpServers"]["seele"]
                listing = json.loads(manifest.read_text())
                review = listing["extensions"]["com.openai"]["review"]
                if mutation == "headers":
                    server["headers"] = {"Authorization": "private"}
                elif mutation == "secret":
                    server["extensions"]["com.openai"]["auth"]["clientSecret"] = "private"
                elif mutation == "credentials":
                    review["credentials"] = "private"
                elif mutation == "coverage":
                    review["test_cases"]["positive"][1]["tools_triggered"] = "list_projects"
                else:
                    review["test_cases"]["negative"][0]["description"] = " "
                config.write_text(json.dumps(data))
                manifest.write_text(json.dumps(listing))
                result = subprocess.run([sys.executable, "package.py"], cwd=root, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse((root / "dist/seele.zip").exists())
