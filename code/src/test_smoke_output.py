"""Synthetic smoke artifacts never overwrite configured research outputs."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import run_pipeline


class SmokeOutputTest(unittest.TestCase):
    def test_configured_outputs_are_untouched(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            configured = root / 'outputs'
            configured.mkdir()
            prior = configured / 'metrics_tinnitus_status.json'
            prior.write_text('prior synthetic sentinel')
            config = root / 'config.yaml'
            config.write_text(f'paths:\n  outputs: "{configured}"\n')
            seen = []

            def fake_train(train, test, outcome, numeric, categorical, out_dir):
                seen.append(out_dir)
                (out_dir / f'metrics_{outcome}.json').write_text('{}')
                return {}

            with patch.object(sys, 'argv', ['run_pipeline.py', '--config', str(config)]), \
                 patch.object(run_pipeline, 'make_synthetic_smoke_data', return_value=(None, None)), \
                 patch.object(run_pipeline, 'train_and_evaluate', side_effect=fake_train), \
                 contextlib.redirect_stdout(io.StringIO()):
                run_pipeline.main()
            self.assertEqual(len(seen), 2)
            self.assertEqual(seen[0], seen[1])
            self.assertNotEqual(seen[0], configured)
            self.assertFalse(seen[0].exists())
            self.assertEqual(prior.read_text(), 'prior synthetic sentinel')
            self.assertEqual(list(configured.iterdir()), [prior])


if __name__ == '__main__':
    unittest.main()
