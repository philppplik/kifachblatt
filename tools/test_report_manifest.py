from datetime import datetime, timezone
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch
from tempfile import TemporaryDirectory
import os

from daily_archive import sync
import gate_reports
import report_landing


class ReportManifestTests(TestCase):
    def test_only_acknowledged_uploads_get_persisted_and_survive_next_build(self):
        with TemporaryDirectory() as work:
            root = Path(work)
            store = root / 'report-archive'
            store.mkdir()
            state = store / 'dates.txt'
            state.write_text('2026-12-05\n2026-02-31\nbad\n')
            out = root / 'berichte'
            out.mkdir()
            pdf = store / '2026-12-07.pdf'
            pdf.write_bytes(b'%PDF-1.7\n' + b'x' * 1500 + b'\n%%EOF')
            pages = out / 'tagesbericht.html'
            pages.write_text('private print')
            with patch.dict(os.environ, {'LW_SECRET': 'dummy'}), patch.object(gate_reports, 'upload', return_value=503):
                with self.assertRaises(SystemExit):
                    gate_reports.main(work)
            self.assertTrue(pdf.exists())
            self.assertTrue(pages.exists())
            self.assertNotIn('2026-12-07', state.read_text())
            with patch.dict(os.environ, {'LW_SECRET': 'dummy'}), patch.object(gate_reports, 'upload', return_value=200):
                gate_reports.main(work)
            self.assertFalse(pdf.exists())
            self.assertFalse(pages.exists())
            self.assertEqual(state.read_text(), '2026-12-07\n2026-12-05\n')
            next_build = datetime(2026, 12, 8, 6, tzinfo=timezone.utc)
            dates = sync(root, out, 'ki-tagesbericht.pdf', 'ki-tagesbericht-', next_build, archive_today=False)
            self.assertEqual(dates, ['2026-12-07', '2026-12-05'])
            self.assertFalse(list(out.glob('*.pdf')), 'metadata never creates a public PDF')
            with patch.object(report_landing.shutil, 'which', return_value=None):
                rendered = report_landing.build(root, root, 'kfb', dates, 'ki-tagesbericht.pdf', 'ki-tagesbericht-')
            self.assertIn('href="/tagesbericht-anmelden?d=2026-12-07"', rendered)
            self.assertIn('href="/tagesbericht-anmelden?d=2026-12-05"', rendered)
