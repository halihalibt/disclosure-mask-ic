import json
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import patch


class Return:
    def __init__(self, calldata):
        self.calldata = calldata


class DisclosureTests(unittest.TestCase):
    def setUp(self):
        self.vm = SimpleNamespace(Return=Return)
        self.nondet = SimpleNamespace()
        api = ModuleType("genlayer")
        api.TreeMap = dict
        api.gl = SimpleNamespace(
            Contract=object, vm=self.vm, nondet=self.nondet,
            public=SimpleNamespace(write=lambda fn: fn, view=lambda fn: fn),
            message=SimpleNamespace(sender_address="0xAlice"),
        )
        path = Path(__file__).resolve().parents[1] / "contracts/disclosure_mask.py"
        with patch.dict(sys.modules, {"genlayer": api}):
            self.contract = runpy.run_path(str(path))["DisclosureMask"]()
        self.contract.records = {}
        self.fixture = json.dumps(["An exhibit opens today.", "Fictional Ada: +1-202-555-0142."])

    def execute(self, leader, validator, accepted):
        outputs = iter([{"labels": leader}, {"labels": validator}])
        self.nondet.exec_prompt = lambda *_args, **_kwargs: next(outputs)

        def run(lead, check):
            result = lead()
            self.assertFalse(check(object()))
            self.assertFalse(check(Return(["KEEP"])))
            self.assertEqual(check(Return(result)), accepted)
            if not accepted:
                raise ValueError("NO_CONSENSUS")
            return result

        self.vm.run_nondet_unsafe = run

    def test_publish_masks_and_replay(self):
        self.execute(["KEEP", "CONTACT"], ["KEEP", "CONTACT"], True)
        self.contract.certify("case1", self.fixture)
        record = json.loads(self.contract.read_job("0xALICE", "case1"))
        self.assertEqual(record["status"], "READY")
        self.assertEqual(record["publication"], [
            {"text": "An exhibit opens today.", "masked": False},
            {"text": "", "masked": True},
        ])
        with self.assertRaisesRegex(ValueError, "JOB_EXISTS"):
            self.contract.certify("case1", self.fixture)

    def test_disagreement_writes_nothing(self):
        self.execute(["KEEP", "KEEP"], ["KEEP", "CONTACT"], False)
        with self.assertRaisesRegex(ValueError, "NO_CONSENSUS"):
            self.contract.certify("case1", self.fixture)
        self.assertEqual(self.contract.read_job("0xAlice", "case1"), "")

    def test_review_withholds_entire_publication(self):
        self.execute(["KEEP", "REVIEW"], ["KEEP", "REVIEW"], True)
        self.contract.certify("case2", self.fixture)
        record = json.loads(self.contract.read_job("0xAlice", "case2"))
        self.assertEqual((record["status"], record["publication"]), ("REVIEW", []))


if __name__ == "__main__":
    unittest.main()
