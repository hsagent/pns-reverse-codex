"""Per-field drag calibration preserves strict menu and empty-hex checks."""
import io
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
import types
import unittest
from unittest.mock import Mock,patch

from pns_minigamer.core.block_stacker import normalize_snapshot

HERE=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'


class StackerCalibrationTests(unittest.TestCase):
    def target_function(self,root):
        pil=types.ModuleType('PIL');pil.Image=pil.ImageChops=object()
        machine=types.ModuleType('case_machine')
        machine.device_serial=lambda:'emulator-5556';machine.tool_path=Mock()
        with patch.dict(sys.modules,{'PIL':pil,'case_machine':machine}):
            function=runpy.run_path(str(HERE/'adb_stacker_step.py'))['cell_targets']
        function.__globals__['HERE']=root
        return function

    def test_release_offset_changes_the_gesture_but_not_the_empty_hex_sample(self):
        with TemporaryDirectory() as directory:
            root=Path(directory);target=self.target_function(root)
            self.assertEqual(target(2,(2,3)),((73,216),(73,216),None))
            profile={'size':[400,650],'cells':[2,3],'origin':[80,156],
                'column_step':60,'row_step':60,'odd_column_offset':-30,'release_offset':[0,26]}
            (root/'stacker-board.local.json').write_text(json.dumps(profile))
            centre,release,sha=target(2,(3,2))
            self.assertEqual(centre,(80,216));self.assertEqual(release,(80,242))
            self.assertEqual(len(sha),64)
            with self.assertRaisesRegex(ValueError,'actual field'):target(2,(2,3,4))
            for change in ({'release_offset':[0,41]},{'column_step':True},
                           {'origin':[900,156]},{'unexpected':True}):
                (root/'stacker-board.local.json').write_text(json.dumps(profile|change))
                with self.subTest(change=change),self.assertRaises(ValueError):target(2,(2,3))

    def test_local_resume_template_still_must_pass_before_the_resume_tap(self):
        state=normalize_snapshot({'cards':[],'cells':[2,3],'score':0,'waits':[
            {'id':1,'cellId':0,'layers':[{'colour':7,'count':3}]}],
            'refreshs':[],'lockScoreCells':{}})
        for accepted in (False,True):
            with self.subTest(accepted=accepted),TemporaryDirectory() as directory:
                root=Path(directory);(root/'stacker-entry.local.png').write_bytes(b'reviewed-menu')
                step=types.ModuleType('adb_stacker_step');step.HERE=root;step.ROOT=root
                step.screen=Mock();step.tap=Mock()
                step.button_guard=Mock(side_effect=None if accepted else ValueError('button mismatch'))
                machine=types.ModuleType('case_machine');machine.tool_path=lambda name:'mock-'+name
                with patch.dict(sys.modules,{'adb_stacker_step':step,'case_machine':machine}):
                    namespace=runpy.run_path(str(HERE/'refresh_stacker.py'))
                child=Mock(stdout=io.BytesIO(b'interface_open\n'),returncode=0)
                child.poll.return_value=0
                def capture(args,**kwargs):
                    Path(args[args.index('--output')+1]).write_text(json.dumps(state.to_dict()))
                    return child
                with patch.object(namespace['subprocess'],'Popen',side_effect=capture), \
                        patch.object(namespace['time'],'sleep'):
                    if accepted:
                        result,comparison=namespace['refresh'](root/'capture',state,True)
                        self.assertTrue(comparison.matches_known_state)
                    else:
                        with self.assertRaisesRegex(ValueError,'button mismatch'):
                            namespace['refresh'](root/'capture',state,True)
                step.button_guard.assert_called_once_with(step.screen.return_value,
                    'stacker-entry.local.png',(291,260,366,278))
                if accepted:step.tap.assert_called_once_with(329,268)
                else:step.tap.assert_not_called()


if __name__=='__main__':unittest.main()
