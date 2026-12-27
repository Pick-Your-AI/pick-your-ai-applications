"""No-network tests of dangerous bootstrap boundaries and resume behavior."""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('provision_github', (HERE / 'provision_github.py') if (HERE / 'provision_github.py').exists() else (HERE.parent / 'scripts/provision_github.py'))
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class ProvisionerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.state = p.State(Path(self.temp.name) / 'state.json')
        self.node = {'id':'APP-PROGRAM','title':'Program','_title':'[APP-PROGRAM] Program',
                     '_body':'<!-- plan-id: APP-PROGRAM -->\n', 'parent_id':None,
                     'status':'Backlog','priority':'Critical','labels':['type: program']}
        self.issue = {'id':101,'node_id':'I_101','number':1,'html_url':'https://github.com/'+p.TARGET+'/issues/1',
                      'title':self.node['_title'],'body':self.node['_body'],'state':'open','labels':[{'name':'type: program'}]}
        self.config = {'fields':[{'name':'Status','type':'SINGLE_SELECT','node_key':'status','options':['Backlog','Done']},
                                 {'name':'Priority','type':'SINGLE_SELECT','node_key':'priority','options':['Critical','Low']}]}

    def runner(self, gh):
        return p.Provisioner(Path(self.temp.name), {'nodes':[self.node]}, self.config, gh, self.state)

    def test_recorded_project_rename_does_not_create_duplicate(self):
        root = Path(self.temp.name)
        (root / 'planning').mkdir()
        (root / 'planning/GITHUB_ESTABLISHMENT_RECEIPT.json').write_text(json.dumps({
            'repository': p.TARGET, 'project_url': 'https://github.com/orgs/Pick-Your-AI/projects/10'}), encoding='utf-8')
        gh = type('Fake', (), {'apply': True})()
        runner = self.runner(gh)
        project = {'id': 'P10', 'number': 10, 'title': 'Renamed project',
                   'url': 'https://github.com/orgs/Pick-Your-AI/projects/10',
                   'readme': None, 'public': False, 'closed': False}
        runner.projects = lambda: ('ORG', [project])
        runner.ensure_project()
        self.assertEqual(runner.project['id'], 'P10')
        self.assertEqual(runner.report['project_title_drift']['observed_title'], 'Renamed project')

    def test_missing_recorded_project_never_falls_back_to_title(self):
        self.state.data['project'] = {'id': 'P10', 'number': 10}
        runner = self.runner(type('Fake', (), {'apply': True})())
        runner.projects = lambda: ('ORG', [{'id': 'P11', 'number': 11, 'title': p.PROJECT_TITLE}])
        with self.assertRaisesRegex(p.BootstrapError, 'refusing duplicate creation'):
            runner.ensure_project()

    def test_default_dry_run_is_offline(self):
        config = dict(self.config, labels=[])
        output = io.StringIO()
        with patch.object(p, 'load_plan', return_value=({'nodes':[self.node]},config)), patch.object(p.subprocess, 'run') as run, contextlib.redirect_stdout(output):
            code = p.main(['--root', self.temp.name])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())['remote_calls'], 0)
        run.assert_not_called()

    def test_duplicate_remote_marker_stops(self):
        another = dict(self.issue, number=2, id=102)
        with self.assertRaisesRegex(p.BootstrapError, 'Duplicate live marker'):
            p.index_issues([self.issue, another])

    def test_multiple_markers_on_one_issue_stops(self):
        issue = dict(self.issue, body=self.issue['body']+'<!-- plan-id: APP-C01 -->')
        with self.assertRaises(p.BootstrapError): p.index_issues([issue])

    def test_preexisting_issue_changed_body_is_not_overwritten(self):
        gh = type('Fake', (), {'apply':True})()
        runner = self.runner(gh)
        with self.assertRaisesRegex(p.BootstrapError, 'preserved'):
            runner.check_issue(self.node, dict(self.issue, body=self.issue['body']+'Human progress'))

    def test_issue_resume_reuses_exact_marker_without_mutation(self):
        gh = type('Fake', (), {'apply':True})()
        runner = self.runner(gh)
        runner.all_issues = lambda: {'APP-PROGRAM':self.issue}
        runner.ensure_issues()
        self.assertEqual(self.state.data['issues']['APP-PROGRAM']['number'],1)
        self.assertEqual(runner.report['issues_verified'],1)

    def test_json_payload_goes_to_stdin_without_shell(self):
        gh = p.GitHub(self.state, apply=True)
        payload = {'title':'literal $(command) and `backticks`','body':'line one\nline two'}
        with patch.object(p.subprocess, 'run', return_value=subprocess.CompletedProcess([],0,'{"id":1}','')) as run:
            self.assertEqual(gh.api('repos/'+p.TARGET+'/issues','POST',payload,mutation=True), {'id':1})
        args, kwargs = run.call_args
        self.assertIsInstance(args[0],list)
        self.assertNotIn('shell',kwargs)
        self.assertEqual(json.loads(kwargs['input']),payload)
        self.assertNotIn('$(command)',str(args[0]))
        self.assertNotIn('pending_action', self.state.data)

    def test_rate_limit_preserves_checkpoint_and_never_retries(self):
        gh = p.GitHub(self.state, apply=True)
        response = subprocess.CompletedProcess([],1,'{"message":"API rate limit exceeded"}','gh: HTTP 403')
        with patch.object(p.subprocess,'run',return_value=response) as run:
            with self.assertRaisesRegex(p.BootstrapError,'rate limit'):
                gh.api('repos/'+p.TARGET+'/issues','POST',{'title':'x'},mutation=True)
        self.assertEqual(run.call_count,1)
        self.assertIn('pending_action',p.read_json(self.state.path))

    def test_timeout_preserves_unknown_outcome(self):
        gh = p.GitHub(self.state,apply=True)
        with patch.object(p.subprocess,'run',side_effect=subprocess.TimeoutExpired('gh',60)) as run:
            with self.assertRaisesRegex(p.BootstrapError,'outcome may be unknown'):
                gh.api('repos/'+p.TARGET+'/issues','POST',{'title':'x'},mutation=True)
        self.assertEqual(run.call_count,1)
        self.assertIn('pending_action',self.state.data)

    def test_verify_cannot_mutate(self):
        gh = p.GitHub(self.state,apply=False)
        with patch.object(p.subprocess,'run') as run:
            with self.assertRaisesRegex(p.BootstrapError,'read-only'):
                gh.api('repos/'+p.TARGET+'/issues','POST',{},mutation=True)
        run.assert_not_called()

    def test_graphql_partial_error_keeps_pending(self):
        gh=p.GitHub(self.state,apply=True)
        response=subprocess.CompletedProcess([],0,'{"data":{"u0":{}},"errors":[{"type":"RATE_LIMITED"}]}','')
        with patch.object(p.subprocess,'run',return_value=response):
            with self.assertRaises(p.BootstrapError):gh.graphql('mutation{x}',mutation=True)
        self.assertIn('pending_action',self.state.data)

    def test_native_parent_conflict_is_never_replaced(self):
        calls=[]
        def api(endpoint,*args,**kwargs):
            calls.append((endpoint,kwargs))
            return {'id':509,'number':509} if endpoint.endswith('/509') else {'id':777,'number':777}
        gh=type('Fake',(),{'apply':True,'api':staticmethod(api)})()
        runner=self.runner(gh);runner.issue_map={'APP-PROGRAM':self.issue}
        with self.assertRaisesRegex(p.BootstrapError,'conflicting native parent'):runner.ensure_parents()
        self.assertFalse(any(c[1].get('mutation') for c in calls))

    def test_existing_project_values_are_preserved(self):
        gh=type('Fake',(),{'apply':True})()
        runner=self.runner(gh);runner.issue_map={'APP-PROGRAM':self.issue};runner.project={'id':'P1'}
        item={'id':'IT1','fieldValues':{'nodes':[{'name':'Done','field':{'name':'Status'}}]}}
        runner.items=lambda:{'I_101':item}
        runner.item_snapshot=lambda _:item
        with self.assertRaisesRegex(p.BootstrapError,'preserving live triage'):runner.ensure_items()

    def test_missing_project_values_batched_and_read_back(self):
        calls=[]
        def graphql(query,variables=None,mutation=False):
            calls.append((query,variables,mutation)); return {}
        gh=type('Fake',(),{'apply':True,'graphql':staticmethod(graphql)})()
        runner=self.runner(gh);runner.issue_map={'APP-PROGRAM':self.issue};runner.project={'id':'P1'}
        runner.field_map={'Status':{'id':'F1','options':[{'id':'O1','name':'Backlog'}]},'Priority':{'id':'F2','options':[{'id':'O2','name':'Critical'}]}}
        first={'I_101':{'id':'IT1','fieldValues':{'nodes':[]}}}
        last={'I_101':{'id':'IT1','fieldValues':{'nodes':[{'name':'Backlog','field':{'name':'Status'}},{'name':'Critical','field':{'name':'Priority'}}]}}}
        responses=iter([first,last]);runner.items=lambda:next(responses)
        runner.item_snapshot=lambda _:first['I_101']
        runner.ensure_items()
        self.assertEqual(len(calls),1)
        self.assertEqual(len(calls[0][1]),2)
        self.assertTrue(calls[0][2])
        self.assertEqual(runner.report['project_values_verified'],2)

    def test_mutation_budget_stops_without_api_call(self):
        gh=p.GitHub(self.state,apply=True,max_mutations=1);gh.mutations=1
        with patch.object(p.subprocess,'run') as run:
            with self.assertRaisesRegex(p.BootstrapError,'budget'):gh.api('graphql','POST',{},mutation=True)
        run.assert_not_called()

    def test_missing_scaffold_never_claims_delivery(self):
        runner=self.runner(type('Fake',(),{'apply':False})())
        runner.verify_scaffold(None)
        self.assertFalse(runner.report['scaffold_committed'])
        self.assertFalse(runner.report['mission_complete'])

    def _git_blob_sha(self, payload):
        return hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest()

    def _scaffold_runner(self, tree_entries, root=None, state=None):
        def api(endpoint, *args, **kwargs):
            if '/commits/' in endpoint:
                return {'commit': {'tree': {'sha': 'a' * 40}}}
            if '/compare/' in endpoint:
                return {'status': 'identical'}
            if '/git/trees/' in endpoint:
                return {'truncated': False, 'tree': tree_entries}
            raise AssertionError(f'unexpected endpoint: {endpoint}')

        gh = type('Fake', (), {'apply': False, 'api': staticmethod(api)})()
        runner = p.Provisioner(root or Path(self.temp.name), {'nodes': [self.node]}, self.config, gh, state or self.state)
        runner.repo = {'default_branch': 'main'}
        return runner

    def test_verify_scaffold_accepts_exact_blobs_and_skips_exact_root_state_files(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        (root / 'scripts').mkdir()
        (root / 'scripts' / 'run.sh').write_bytes(b'#!/bin/sh\n')
        (root / 'state.json').write_text('{"version": 1, "target": "' + p.TARGET + '"}\n', encoding='utf-8')
        (root / 'state.json.tmp').write_text('{}', encoding='utf-8')
        (root / 'state.json.lock').write_text('', encoding='utf-8')
        (root / '.bootstrap-started.json').write_text('{}', encoding='utf-8')
        (root / '.git').mkdir()
        (root / '.git' / 'HEAD').write_text('ref: refs/heads/main\n', encoding='utf-8')
        (root / '__pycache__').mkdir()
        (root / '__pycache__' / 'x.pyc').write_bytes(b'pyc')
        tree = [
            {'path': 'scripts', 'type': 'tree', 'mode': '040000', 'sha': 'd' * 40},
            {'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'hello')},
            {'path': 'scripts/run.sh', 'type': 'blob', 'mode': '100755', 'sha': self._git_blob_sha(b'#!/bin/sh\n')},
        ]
        runner = self._scaffold_runner(tree)
        runner.verify_scaffold('1' * 40)
        self.assertTrue(runner.report['scaffold_committed'])
        self.assertEqual(runner.report['scaffold_files_verified'], 2)

    def test_verify_scaffold_rejects_extra_remote_file(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        tree = [
            {'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'hello')},
            {'path': '.github/workflows/injected.yml', 'type': 'blob', 'mode': '100644', 'sha': 'b' * 40},
        ]
        runner = self._scaffold_runner(tree)
        with self.assertRaisesRegex(p.BootstrapError, r'extra remote files.*\.github/workflows/injected\.yml'):
            runner.verify_scaffold('1' * 40)
        self.assertFalse(runner.report['scaffold_committed'])

    def test_verify_scaffold_rejects_changed_file_content(self):
        (Path(self.temp.name) / 'a.txt').write_bytes(b'hello')
        tree = [{'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'world')}]
        runner = self._scaffold_runner(tree)
        with self.assertRaisesRegex(p.BootstrapError, 'does not match supplied committed revision: a.txt'):
            runner.verify_scaffold('1' * 40)
        self.assertFalse(runner.report['scaffold_committed'])

    def test_verify_scaffold_rejects_git_submodule_entry(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        tree = [
            {'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'hello')},
            {'path': 'submod', 'type': 'commit', 'mode': '160000', 'sha': 'c' * 40},
        ]
        runner = self._scaffold_runner(tree)
        with self.assertRaisesRegex(p.BootstrapError, 'unsupported Git entry'):
            runner.verify_scaffold('1' * 40)
        self.assertFalse(runner.report['scaffold_committed'])

    def test_verify_scaffold_rejects_remote_symlink_entry(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        tree = [
            {'path': 'a.txt', 'type': 'blob', 'mode': '120000', 'sha': self._git_blob_sha(b'hello')},
        ]
        runner = self._scaffold_runner(tree)
        with self.assertRaisesRegex(p.BootstrapError, 'unsupported Git entry'):
            runner.verify_scaffold('1' * 40)
        self.assertFalse(runner.report['scaffold_committed'])

    def test_verify_scaffold_rejects_invalid_remote_tree_entries(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        sha_a = self._git_blob_sha(b'hello')
        blob = {'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': sha_a}
        folder = {'path': 'dir', 'type': 'tree', 'mode': '040000', 'sha': 'd' * 40}
        cases = [
            ('tree_is_not_a_list', 'readback is malformed', None),
            ('entry_is_not_an_object', 'malformed entry', ['a.txt']),
            ('missing_blob_mode', 'unsupported Git entry', [{'path': 'a.txt', 'type': 'blob', 'sha': sha_a}]),
            ('bad_tree_mode', 'unsupported Git entry', [dict(folder, mode='120000'), blob]),
            ('missing_tree_mode', 'unsupported Git entry', [{'path': 'dir', 'type': 'tree', 'sha': 'd' * 40}, blob]),
            ('missing_tree_path', 'invalid or duplicate path', [{'type': 'tree', 'mode': '040000', 'sha': 'd' * 40}, blob]),
            ('empty_tree_path', 'invalid or duplicate path', [dict(folder, path=''), blob]),
            ('numeric_tree_path', 'invalid or duplicate path', [dict(folder, path=7), blob]),
            ('duplicate_blob_path', 'invalid or duplicate path', [blob, blob]),
            ('duplicate_tree_path', 'invalid or duplicate path', [folder, folder, blob]),
            ('tree_and_blob_share_path', 'invalid or duplicate path', [dict(folder, path='a.txt'), blob]),
        ]
        for label, reason, tree in cases:
            with self.subTest(case=label):
                runner = self._scaffold_runner(tree)
                with self.assertRaisesRegex(p.BootstrapError, reason):
                    runner.verify_scaffold('1' * 40)
                self.assertFalse(runner.report['scaffold_committed'])

    def test_verify_scaffold_does_not_skip_nested_or_unrelated_state_filenames(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        sha_a = self._git_blob_sha(b'hello')
        tree = [{'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': sha_a}]

        for rel_path in ('sub/.bootstrap-started.json', 'sub/state.json', 'sub/state.json.tmp', 'sub/state.json.lock'):
            with self.subTest(rel_path=rel_path):
                nested = root / rel_path
                nested.parent.mkdir(parents=True, exist_ok=True)
                nested.write_bytes(b'sneaky')
                try:
                    runner = self._scaffold_runner(tree)
                    with self.assertRaisesRegex(p.BootstrapError, rel_path):
                        runner.verify_scaffold('1' * 40)
                    self.assertFalse(runner.report['scaffold_committed'])
                finally:
                    nested.unlink()

        # External checkpoint path outside root must not skip a root file sharing its basename.
        with tempfile.TemporaryDirectory() as external_dir:
            external_state = p.State(Path(external_dir) / 'shared.json')
            (root / 'shared.json').write_bytes(b'repo-file')
            try:
                runner = self._scaffold_runner(tree, state=external_state)
                with self.assertRaisesRegex(p.BootstrapError, 'shared.json'):
                    runner.verify_scaffold('1' * 40)
                self.assertFalse(runner.report['scaffold_committed'])
            finally:
                (root / 'shared.json').unlink()

        # Legitimately committed nested file named .bootstrap-started.json is verified and counted.
        nested = root / 'sub' / '.bootstrap-started.json'
        nested.parent.mkdir(parents=True, exist_ok=True)
        nested.write_bytes(b'tracked-nested')
        tree_with_nested = tree + [
            {'path': 'sub/.bootstrap-started.json', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'tracked-nested')},
        ]
        runner = self._scaffold_runner(tree_with_nested)
        runner.verify_scaffold('1' * 40)
        self.assertTrue(runner.report['scaffold_committed'])
        self.assertEqual(runner.report['scaffold_files_verified'], 2)

    def test_verify_scaffold_rejects_local_symlinks_including_state_paths(self):
        root = Path(self.temp.name)
        (root / 'a.txt').write_bytes(b'hello')
        tree = [{'path': 'a.txt', 'type': 'blob', 'mode': '100644', 'sha': self._git_blob_sha(b'hello')}]

        # Symlink pointing to a state file must still be rejected.
        (root / '.bootstrap-started.json').write_text('{}', encoding='utf-8')
        link_to_state = root / 'link-to-state'
        os.symlink(root / '.bootstrap-started.json', link_to_state)
        try:
            runner = self._scaffold_runner(tree)
            with self.assertRaisesRegex(p.BootstrapError, 'symlink'):
                runner.verify_scaffold('1' * 40)
            self.assertFalse(runner.report['scaffold_committed'])
        finally:
            link_to_state.unlink()
            (root / '.bootstrap-started.json').unlink()

        # Symlink placed at the root marker path itself must be rejected.
        marker_link = root / '.bootstrap-started.json'
        os.symlink(root / 'a.txt', marker_link)
        try:
            runner = self._scaffold_runner(tree)
            with self.assertRaisesRegex(p.BootstrapError, 'symlink'):
                runner.verify_scaffold('1' * 40)
            self.assertFalse(runner.report['scaffold_committed'])
        finally:
            marker_link.unlink()

    def test_verify_scaffold_rejects_empty_scaffold(self):
        runner = self._scaffold_runner([])
        with self.assertRaisesRegex(p.BootstrapError, 'no verifiable files'):
            runner.verify_scaffold('1' * 40)
        self.assertFalse(runner.report['scaffold_committed'])

    def test_main_rejects_nonfinite_and_invalid_mutation_delay_and_budget(self):
        invalid_argvs = [
            ['--root', self.temp.name, '--mutation-delay', 'nan'],
            ['--root', self.temp.name, '--mutation-delay=-nan'],
            ['--root', self.temp.name, '--mutation-delay', 'inf'],
            ['--root', self.temp.name, '--mutation-delay=-inf'],
            ['--root', self.temp.name, '--mutation-delay', '0.5'],
            ['--root', self.temp.name, '--mutation-delay', '60.1'],
            ['--root', self.temp.name, '--max-mutations', '-1'],
        ]
        for argv in invalid_argvs:
            with self.subTest(argv=argv):
                err = io.StringIO()
                with patch.object(p, 'load_plan') as load_plan, patch.object(p.subprocess, 'run') as run, contextlib.redirect_stderr(err):
                    code = p.main(argv)
                self.assertEqual(code, 2)
                payload = json.loads(err.getvalue())
                self.assertEqual(payload['status'], 'incomplete')
                load_plan.assert_not_called()
                run.assert_not_called()

        config = dict(self.config, labels=[])
        for argv in (['--root', self.temp.name, '--mutation-delay', '1', '--max-mutations', '0'],
                     ['--root', self.temp.name, '--mutation-delay', '60', '--max-mutations', '5']):
            with self.subTest(valid_argv=argv):
                out = io.StringIO()
                with patch.object(p, 'load_plan', return_value=({'nodes': [self.node]}, config)), contextlib.redirect_stdout(out):
                    code = p.main(argv)
                self.assertEqual(code, 0)

    def test_github_init_rejects_nonfinite_delay_and_negative_budget(self):
        for kwargs in ({'delay': float('nan')}, {'delay': float('inf')}, {'delay': -0.1}, {'delay': True},
                       {'max_mutations': -1}, {'max_mutations': True}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(p.BootstrapError):
                    p.GitHub(self.state, **kwargs)

if __name__=='__main__':unittest.main()
