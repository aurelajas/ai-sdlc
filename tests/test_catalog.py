import unittest
import catalog

class CatalogTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(catalog.list_skills()),19)
        self.assertEqual(len(catalog.list_agents()),9)
        self.assertEqual(len(catalog.list_loops()),6)
    def test_references(self):
        skills={s["name"] for s in catalog.list_skills()}
        agents={a["name"] for a in catalog.list_agents()}
        loops={l["name"] for l in catalog.list_loops()}
        profiles=catalog.get_model_policy()["profiles"]
        for loop in catalog.list_loops():
            for step in loop["steps"]:
                self.assertIn(step["skill"],skills)
                self.assertIn(step["agent"],agents)
                self.assertIn(step["model_profile"],profiles)
            self.assertIn(loop["on_failure"]["return_to"],loops)
            self.assertIn(loop["on_success"]["next_loop"],loops|{None})
    def test_qa_is_not_development(self):
        qa=catalog.get_loop("qa")
        self.assertNotIn("implement-ticket",[s["skill"] for s in qa["steps"]])
        self.assertIn("review-code",[s["skill"] for s in catalog.get_loop("development")["steps"]])
    def test_reject_paths(self):
        for getter in (catalog.get_skill,catalog.get_agent,catalog.get_loop,catalog.get_template,catalog.get_standard):
            with self.assertRaises(ValueError): getter("../README")
    def test_templates(self):
        for name in ("requirements","design","implementation-plan","issue","defect","qa-report","review","pull-request","release-readiness","release-notes","state"):
            self.assertTrue(catalog.get_template(name))
if __name__=="__main__": unittest.main()
