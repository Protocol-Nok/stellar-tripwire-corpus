import importlib.util
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_validator(rel_path):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_validator(module, root):
    module.ROOT = root
    out = StringIO()
    with redirect_stdout(out):
        try:
            module.main()
        except SystemExit as exc:
            return exc.code, out.getvalue()
    return 0, out.getvalue()


class SchemaVersionTests(unittest.TestCase):
    def check_unsupported(self, validator_rel, manifest_rel):
        module = load_validator(validator_rel)
        manifest = json.loads((ROOT / manifest_rel).read_text())
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            entries = ROOT / Path(manifest_rel).parent / "entries"
            (tmp_root / "entries").symlink_to(entries)
            for schema in (2, None, "1"):
                with self.subTest(schema=schema):
                    (tmp_root / "manifest.json").write_text(
                        json.dumps(dict(manifest, schema=schema))
                    )
                    code, out = run_validator(module, tmp_root)
                    self.assertEqual(code, 1)
                    self.assertIn(f"unsupported schema {schema!r}", out)
                    self.assertIn("this validator knows {1}", out)

    def test_root_unsupported_schema(self):
        self.check_unsupported("validate.py", "manifest.json")

    def test_replay_unsupported_schema(self):
        self.check_unsupported("replay/validate.py", "replay/manifest.json")

    def test_committed_corpora_pass(self):
        for validator_rel, manifest_rel in (
            ("validate.py", "manifest.json"),
            ("replay/validate.py", "replay/manifest.json"),
        ):
            with self.subTest(validator=validator_rel):
                module = load_validator(validator_rel)
                manifest = json.loads((ROOT / manifest_rel).read_text())
                self.assertIn(manifest["schema"], module.SCHEMA_VERSIONS)
                code, out = run_validator(module, ROOT / Path(manifest_rel).parent)
                self.assertEqual(code, 0)
                self.assertTrue(out.startswith("ok: "))
