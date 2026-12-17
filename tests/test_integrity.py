import io
import tempfile
import unittest
import zipfile
from pathlib import Path
from scripts.validate import ROOT, check_zip, safe, sha, validate

class IntegrityTests(unittest.TestCase):
    def test_live_snapshot(self):
        r=validate(ROOT)
        self.assertEqual(r["verdict"],"PASS_SCOPED")
        self.assertGreaterEqual(r["zip_packages"],4)

    def test_paths(self):
        self.assertTrue(safe("files/foo.csv"))
        for name in ("../x","/etc/passwd","files/../outside","x\\y","files//x","./x",""):
            self.assertFalse(safe(name),name)

    def test_zip_good_and_modified(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"t.zip"
            for data, ok in ((b"original",True),(b"tampered",False)):
                with zipfile.ZipFile(p,"w") as z:
                    z.writestr("item",data)
                    z.writestr("SHA256SUMS",sha(b"original")+"  item\n")
                if ok:self.assertEqual(check_zip(p),1)
                else:
                    with self.assertRaises(ValueError):check_zip(p)
    
    def test_zip_unmanifested(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"t.zip"
            with zipfile.ZipFile(p,"w") as z:
                z.writestr("item",b"x");z.writestr("SHA256SUMS","")
            with self.assertRaises(ValueError):check_zip(p)

if __name__=="__main__":unittest.main()
