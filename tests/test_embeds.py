from pathlib import Path
import unittest,xml.etree.ElementTree as ET
class EmbedTests(unittest.TestCase):
 def test_loaded_embeds_resolve_and_libstub_is_loaded_once(self):
  root=Path(__file__).resolve().parents[1];paths={p.relative_to(root).as_posix().casefold() for p in root.rglob('*')if p.is_file()};refs=[x.get('file').replace('\\','/')for x in ET.parse(root/'embeds.xml').iter()if x.get('file')]
  self.assertEqual(['Libs/LibStub/LibStub.lua'],[n for n in refs if n.casefold().endswith('libstub.lua')])
  for name in refs:self.assertIn(name.casefold(),paths,name)
if __name__=='__main__':unittest.main()
