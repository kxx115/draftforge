import unittest
from scout.engine import *
class T(unittest.TestCase):
 def test_valid(self): self.assertEqual(validate_draft(["Aatrox","Sejuani","Ahri","Jinx","Thresh"],[]),[])
 def test_fearless(self): self.assertIn("fearless reuse",validate_draft(["Aatrox","Sejuani","Ahri","Jinx","Thresh"],[],["Ahri"]))
 def test_score(self): self.assertGreater(score_matchup(["Aatrox","Sejuani","Ahri","Jinx","Thresh"],["Renekton","Vi","Orianna","Ashe","Lulu"])[0],0)
 def test_rec(self): self.assertTrue(recommend(["Ahri"],["Orianna"],[]))
 def test_banned(self): self.assertIn("pick banned",validate_draft(["Aatrox","Sejuani","Ahri","Jinx","Thresh"],["Ahri"]))
if __name__=="__main__": unittest.main()
