import os, unittest, requests
from dotenv import load_dotenv
load_dotenv()
BASE=os.getenv("API_BASE_URL","http://127.0.0.1:5000").rstrip("/")
KEY=os.getenv("PYTHON_API_KEY","")
class StudentSearchTests(unittest.TestCase):
    def call(self, code, key=KEY):
        headers={"X-API-KEY":key} if key else {}
        return requests.get(BASE+"/api/students/search",params={"q":code},headers=headers,timeout=8)
    def test_valid_student(self):
        r=self.call(os.getenv("TEST_EXISTING_STUDENT_CODE","DEMO1001"))
        self.assertEqual(r.status_code,200,r.text); self.assertTrue(r.json().get("success"))
        self.assertGreaterEqual(r.json().get("total",0),1)
    def test_unknown_student(self):
        r=self.call("NO_SUCH_DEMO_CODE")
        self.assertEqual(r.status_code,200,r.text); self.assertEqual(r.json().get("total"),0)
    def test_missing_key(self):
        self.assertEqual(self.call("DEMO1001",key="").status_code,401)
    def test_invalid_key(self):
        self.assertEqual(self.call("DEMO1001",key="invalid-test-key").status_code,401)
    def test_empty_query(self):
        h={"X-API-KEY":KEY} if KEY else {}
        r=requests.get(BASE+"/api/students/search",headers=h,timeout=8)
        self.assertEqual(r.status_code,400)
    def test_special_characters(self):
        r=self.call("ABC@123")
        self.assertIn(r.status_code,(200,400))
        if r.status_code==200: self.assertEqual(r.json().get("total"),0)
if __name__=="__main__": unittest.main(verbosity=2)
