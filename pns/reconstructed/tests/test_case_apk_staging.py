"""Installed-APK staging boundaries without an emulator or package reads."""
from pathlib import Path
import runpy
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock,patch
import zipfile

HERE=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
machine=types.ModuleType('case_machine')
machine.device_serial=Mock(side_effect=AssertionError('No device identity access before authorization'))
machine.tool_path=Mock(side_effect=AssertionError('No ADB resolution before authorization'))
with patch.dict(sys.modules,{'case_machine':machine}):
    MODULE=runpy.run_path(str(HERE/'stage_installed_game_apks.py'))


class ApkStagingTests(unittest.TestCase):
    def test_missing_specific_target_scope_stops_before_adb_or_outputs(self):
        with tempfile.TemporaryDirectory() as temp:
            scope=Path(temp)/'scope.md'
            scope.write_text('## auth\n- status: granted\n')
            with self.assertRaisesRegex(ValueError,'separate target authorization'):
                MODULE['require_scope'](scope)
            namespace=MODULE['main'].__globals__
            with patch.object(sys,'argv',['stage','--output',str(Path(temp)/'not-created')]), \
                 patch.dict(namespace,require_scope=Mock(side_effect=ValueError('No target grant'))), \
                 self.assertRaisesRegex(ValueError,'No target grant'):
                MODULE['main']()
            self.assertFalse((Path(temp)/'not-created').exists())
        machine.device_serial.assert_not_called()
        machine.tool_path.assert_not_called()

    def test_scope_status_and_package_need_exact_lines_in_the_right_section(self):
        marker='## android_static_authorization_20261126\n'
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'scope.md'
            for content in ('- status: denied\n- target_package: com.global.ztmslg.huawei',
                            '- status: granted_extra\n- target_package: com.global.ztmslg.huawei',
                            '- status: granted\n- target_package: com.global.ztmslg',
                            '- status: denied\n## other\n- status: granted\n- target_package: com.global.ztmslg.huawei'):
                p.write_text(marker+content)
                with self.subTest(content=content),self.assertRaises(ValueError):
                    MODULE['require_scope'](p)
            p.write_text(marker+'- status: granted\n- target_package: com.global.ztmslg.huawei\n')
            MODULE['require_scope'](p)

    def test_only_safe_installed_apks_of_the_authorized_package_are_accepted(self):
        path='/data/app/~~abc==/com.global.ztmslg.huawei-Ab_C+==/base.apk'
        self.assertEqual(MODULE['installed_paths']('package:'+path+'\n'),[path])
        for output in ('package:/data/data/com.global.ztmslg.huawei/a.apk',
                       'package:/data/app/com.global.ztmslg-other/base.apk',
                       'package:/data/app/com.global.ztmslg.huawei-x/../other.apk',
                       'package:'+path+';echo bad',
                       'package:'+path+'\npackage:'+path, ''):
            with self.subTest(output=output),self.assertRaises(ValueError):
                MODULE['installed_paths'](output)

    def test_zip_inventory_never_extracts_even_traversal_names(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/'sample.apk'
            with zipfile.ZipFile(p,'w') as archive:
                archive.writestr('assets/config/CardMaster.json','{}')
                archive.writestr('lib/arm64-v8a/libgame.so',b'not executed')
                archive.writestr('../not-extracted.txt','never extracted')
            result=MODULE['zip_inventory'](p)
            self.assertEqual(result['entry_count'],3)
            self.assertEqual(result['rule_candidates'],['assets/config/CardMaster.json'])
            self.assertEqual(result['native_libraries'],['lib/arm64-v8a/libgame.so'])
            self.assertEqual(list(Path(temp).iterdir()),[p])


if __name__=='__main__':
    unittest.main()
