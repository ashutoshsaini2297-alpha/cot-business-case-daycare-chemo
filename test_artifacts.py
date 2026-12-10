import csv,unittest
from pathlib import Path
class BusinessCaseTests(unittest.TestCase):
 def test_assumptions_have_classification(self):
  with Path('assumptions_template.csv').open(newline='') as f: rows=list(csv.DictReader(f))
  self.assertGreaterEqual(len(rows),5)
  self.assertIn('classification',rows[0])
  self.assertTrue(all(r['classification'] in {'illustrative_assumption','local_data_required'} for r in rows))
 def test_case_contains_decision_and_risk_sections(self):
  s=Path('business_case.md').read_text().lower(); self.assertIn('risk',s); self.assertIn('pilot',s)
if __name__=='__main__': unittest.main()
