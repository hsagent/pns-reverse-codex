"""New-round evidence cannot be silently joined to a won older round."""
import hashlib
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest

from pns_minigamer.core.block_stacker_apk_rules import APK_RULES_ID
from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits
from pns_minigamer.plan_block_stacker import plan_file


class RoundAuditTests(unittest.TestCase):
    def test_explicit_round_prefix_replays_its_baseline_and_mixed_rounds_fail(self):
        script=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis/audit_apk_live_checkpoints.py'
        audit=runpy.run_path(str(script))['audit']
        with TemporaryDirectory() as directory:
            notes=Path(directory);here=notes/'native-analysis';here.mkdir()
            audit.__globals__.update(HERE=here,NOTES=notes)
            sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
            for round_id in (1,2):
                before=here/f'round{round_id}-baseline-server.json'
                data={'cards':[],'cells':[1,2,3],'score':0,'waits':[
                    {'id':round_id,'cellId':0,'layers':[{'colour':round_id,'count':1}]}],
                    'refreshs':[],'lockScoreCells':{}}
                before.write_text(json.dumps(data))
                plan_path=notes/f'round{round_id}-plan.json'
                plan=plan_file(before,limits=FullBufferLimits(4,100,1))
                plan_path.write_text(json.dumps(plan))
                move=plan['selected_plan'][0]
                prefix=here/f'apk-live-r{round_id}-one'
                after=prefix.with_name(prefix.name+'-server.json')
                after.write_text(json.dumps(move['expected']))
                evidence={'status':'full_server_endpoint_confirmed','apk_rules_id':APK_RULES_ID,
                    'before_sha256':sha(before),'server_sha256':sha(after),
                    'full_buffer_plan':plan_path.name,'full_buffer_plan_sha256':sha(plan_path),
                    'action':move['action'],'expected_score':move['score_after'],
                    'source_steps':list(move['source_steps'])}
                prefix.with_name(prefix.name+'-audit.json').write_text(json.dumps(evidence))
            with self.assertRaisesRegex(ValueError,'previous actual endpoint'):audit()
            for round_id in (1,2):
                result=audit(f'apk-live-r{round_id}-')
                self.assertEqual(result['placements'],1)
                self.assertEqual(result['records'][0]['action'][0],round_id)
            with self.assertRaisesRegex(ValueError,'case-local'):audit('../*')


if __name__=='__main__':unittest.main()
