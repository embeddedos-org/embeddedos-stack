"""
tests/test_smoke.py
Collects the eai-edge smoke test into the pytest suite.

tests/eai-edge/smoke_test.py is named for CTest, not for pytest, so pytest's
default `test_*.py` discovery never picked it up and it only ran when invoked
by hand. This module imports and drives it so the smoke category is exercised
by a normal `pytest` run.
"""

import importlib.util
import sys
import unittest
from pathlib import Path

import pytest

pytestmark = pytest.mark.smoke

_SMOKE = Path(__file__).resolve().parent / "eai-edge" / "smoke_test.py"


def _load_smoke_module():
    """Import smoke_test.py by path — 'eai-edge' is not a valid package name."""
    spec = importlib.util.spec_from_file_location("efab_eai_edge_smoke", _SMOKE)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load smoke test from {_SMOKE}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class TestEaiEdgeSmoke(unittest.TestCase):

    def test_smoke_file_exists(self):
        """The smoke test CTest invokes must actually be present."""
        self.assertTrue(_SMOKE.is_file(), f"missing {_SMOKE}")

    def test_eai_edge_smoke_passes(self):
        """run_smoke() drives eNI -> eIPC -> eAI and must return 0."""
        smoke = _load_smoke_module()
        self.assertEqual(smoke.run_smoke(timeout_s=60.0), 0)

    def test_eipc_loopback_preserves_payload(self):
        """The eIPC loopback stage must echo the payload byte-for-byte."""
        smoke = _load_smoke_module()
        payload = b"efab-smoke-payload"
        self.assertEqual(smoke.stage_eipc_loopback(payload), payload)

    def test_eai_stub_rejects_unexpected_event_type(self):
        """The eAI sink must reject an event that is not an eni.intent."""
        smoke = _load_smoke_module()
        with self.assertRaises(RuntimeError):
            smoke.stage_eai_agent_stub({"type": "not.an.intent"})
