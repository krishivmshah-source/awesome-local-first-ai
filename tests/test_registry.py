from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.build_directory import load_and_validate, render_readme, render_svg_chart


class TestLocalFirstAiRegistry(unittest.TestCase):
    def test_production_registry_validates_and_renders(self) -> None:
        root = Path(__file__).resolve().parents[1]
        data = load_and_validate(root / "registry" / "projects.toml")
        self.assertGreaterEqual(len(data["projects"]), 18)
        readme = render_readme(data)
        self.assertIn("`archived`", readme)
        self.assertIn("`active`", readme)
        svg = render_svg_chart(data["projects"])
        self.assertTrue(svg.startswith("<svg"))

    def test_rejects_unapproved_license_or_duplicate(self) -> None:
        bad_toml = """
[meta]
title = "Bad"
maintainer = "test"
schema_version = "1.0"
""" + "\n".join(
            f"""
[[projects]]
name = "proj-{i}"
repo = "o/r{i}"
url = "https://github.com/o/r0"
category = "Cat"
status = "ACTIVE"
license = "WTFPL"
language = "Rust"
hardware = ["CPU-SIMD"]
ram_floor = "<100MB"
summary = "Summary"
"""
            for i in range(12)
        )
        with tempfile.NamedTemporaryFile("w", suffix=".toml", delete=False) as tf:
            tf.write(bad_toml)
            p = Path(tf.name)
        with self.assertRaises(ValueError):
            load_and_validate(p)
        p.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
