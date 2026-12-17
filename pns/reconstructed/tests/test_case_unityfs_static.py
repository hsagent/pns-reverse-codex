"""APK data decompression bounds; never loads target native or managed code."""
from pathlib import Path
import runpy
import struct
import unittest

HERE=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
MODULE=runpy.run_path(str(HERE/'unityfs_static_reader.py'))


class UnityStaticReaderTests(unittest.TestCase):
    def test_lz4_literals_and_overlapping_match(self):
        self.assertEqual(MODULE['lz4_block'](b'\x50hello',5),b'hello')
        self.assertEqual(MODULE['lz4_block'](b'\x32abc\x03\x00',9),b'abcabcabc')

    def test_lz4_bad_offsets_sizes_and_truncation_reject(self):
        for data,size in ((b'\x00\x00\x00',4),(b'\x10a\x02\x00',5),
                          (b'\x50hell',5),(b'\xf0',15),(b'\x50hello',4)):
            with self.subTest(data=data),self.assertRaises(ValueError):
                MODULE['lz4_block'](data,size)

    def test_minimal_uncompressed_bundle_has_only_a_data_payload(self):
        payload=b'never executed'
        table=bytes(16)+struct.pack('>I',1)+struct.pack('>IIH',len(payload),len(payload),0)
        table+=struct.pack('>IQQI',1,0,len(payload),0)+b'../not-an-extraction-path\0'
        header=b'UnityFS\0'+struct.pack('>I',8)+b'5.x.x\0'+b'2022.3.62f1\0'
        size=((len(header)+20+15)//16)*16+len(table)+len(payload)
        header+=struct.pack('>QIII',size,len(table),len(table),64)
        header+=bytes((-len(header))%16)
        data=header+table+payload
        actual,nodes,decoded=MODULE['read_bundle'](data)
        self.assertEqual(actual['size'],len(data))
        self.assertEqual(decoded,payload)
        self.assertEqual(nodes[0]['name'],'../not-an-extraction-path')
        self.assertEqual(MODULE['read_bundle'](data,prefix_bytes=5)[2],payload[:5])
        with self.assertRaises(ValueError):
            MODULE['read_bundle'](data,prefix_bytes=len(payload)+1)


if __name__=='__main__':
    unittest.main()
