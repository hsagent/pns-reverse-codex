"""Data-only selected asset decoding; target scripts are never executed."""
from pathlib import Path
import runpy
import struct
import unittest

HERE=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
decode=runpy.run_path(str(HERE/'extract_apk_cardmaster_text.py'))['decode_named_textasset']
series_table=runpy.run_path(str(HERE/'audit_apk_rules_recovery.py'))['series_table']


def asset(name,text):
    key=name.encode('ascii')
    raw=struct.pack('<I',len(key))+key
    raw+=bytes((-len(raw))%4)
    content=bytes(value^0x5d for value in text.encode('utf-8'))
    return raw+struct.pack('<I',len(content))+content


class ApkTextTests(unittest.TestCase):
    def test_unique_length_prefixed_asset_is_decoded_as_text_only(self):
        source='\r\n\r\nExample = {}\r\nfunction Example:NeverRun() error("data only") end'
        decoded,record=decode(asset('Example',source),'Example')
        self.assertEqual(decoded,source)
        self.assertEqual(record['xor_byte'],93)
        self.assertEqual(record['script_size'],len(source))
        self.assertEqual(len(record['decoded_sha256']),64)

    def test_missing_ambiguous_and_unsafe_names(self):
        self.assertIsNone(decode(b'Example','Example'))
        data=asset('Example','local data = {}')
        with self.assertRaises(ValueError):
            decode(data+bytes((-len(data))%4)+data,'Example')
        with self.assertRaises(ValueError):
            decode(data,'../Example')

    def test_truncated_oversized_and_binary_assets_reject(self):
        raw=asset('Example','local data = {}')
        for data in (raw[:-1],raw[:12]+struct.pack('<I',2**30),asset('Example','\0binary')):
            with self.subTest(data=data),self.assertRaises(ValueError):
                decode(data,'Example')

    def test_numeric_lua_defaults_are_expanded_without_a_vm(self):
        text=('local CardMasterSeriesDispel = {["1"]={},["2"]={["id"]=2,["score"]=12}}\r\n'
              'local __default_values = {["id"]=1,["minNum"]=1,["maxNum"]=1,["score"]=6}')
        self.assertEqual(series_table(text)[0],{'id':1,'minNum':1,'maxNum':1,'score':6})
        self.assertEqual(series_table(text)[1]['score'],12)

    def test_table_expressions_and_duplicate_ids_are_not_evaluated(self):
        for body in ('["1"]={["score"]=os.execute("never run")}',
                     '["1"]={},["1"]={}', '["1"]={["id"]=2}'):
            text=('local CardMasterSeriesDispel = {'+body+'}\r\n'
                  'local __default_values = {["id"]=1,["minNum"]=1,["maxNum"]=1,["score"]=6}')
            with self.subTest(body=body),self.assertRaises(ValueError):
                series_table(text)


if __name__=='__main__':
    unittest.main()
