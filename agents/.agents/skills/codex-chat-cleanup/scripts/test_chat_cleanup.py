#!/usr/bin/env python3
"""Pure safety tests for chat_cleanup.py; never connects to live Codex state."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("chat_cleanup.py")
SPEC = importlib.util.spec_from_file_location("chat_cleanup", SCRIPT)
assert SPEC and SPEC.loader
cleanup = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cleanup)


def thread(thread_id: str, *, status: str = "notLoaded", parent: str | None = None):
    return {
        "id": thread_id,
        "name": thread_id,
        "preview": "",
        "createdAt": 1_700_000_000,
        "updatedAt": 1_700_000_000,
        "recencyAt": 1_700_000_000,
        "path": None,
        "cwd": "/tmp/project",
        "parentThreadId": parent,
        "source": "cli",
        "status": {"type": status},
    }


class FakeClient:
    def __init__(self):
        self.inventory = {
            "root": (thread("root"), False),
            "child": (thread("child", parent="root"), False),
            "active": (thread("active", status="active"), False),
        }

    def list_inventory(self):
        return dict(self.inventory)

    def list_descendants(self, thread_id):
        if thread_id == "root":
            return {"child": self.inventory["child"]}
        return {}

    def goal_status(self, thread_id):
        return None, None


class CleanupSafetyTests(unittest.TestCase):
    def test_plan_expands_descendants_and_deduplicates_roots(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = cleanup.build_plan(
                FakeClient(),
                ["root", "child"],
                Path(directory),
                1_800_000_000,
                None,
                set(),
                True,
            )
        self.assertEqual(plan["rootIds"], ["root"])
        self.assertEqual(plan["threadCount"], 2)
        self.assertEqual(plan["descendantCount"], 1)
        self.assertTrue(plan["confirmationToken"].startswith("DELETE-"))

    def test_plan_blocks_current_thread(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = cleanup.build_plan(
                FakeClient(),
                ["root"],
                Path(directory),
                1_800_000_000,
                "root",
                set(),
                True,
            )
        self.assertIsNone(plan["confirmationToken"])
        self.assertTrue(any("calling thread" in item for item in plan["blockers"]))

    def test_plan_blocks_external_runtime_protection(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = cleanup.build_plan(
                FakeClient(),
                ["root"],
                Path(directory),
                1_800_000_000,
                None,
                {"child"},
                True,
            )
        self.assertIsNone(plan["confirmationToken"])
        self.assertTrue(any("reported active" in item for item in plan["blockers"]))

    def test_plan_requires_runtime_scan(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(cleanup.CleanupError):
                cleanup.build_plan(
                    FakeClient(),
                    ["root"],
                    Path(directory),
                    1_800_000_000,
                    None,
                    set(),
                    False,
                )


if __name__ == "__main__":
    unittest.main()
