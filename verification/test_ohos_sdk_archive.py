"""归档检查器的合成 fixture；不把此测试当作 Hvigor 编译证据。"""
import importlib.util
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('verify_ohos_sdk', ROOT / 'scripts/verify-ohos-sdk.py')
verifier = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verifier)


class HarInventoryTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.archive = Path(self.directory.name) / 'fixture.har'
        self.source = ROOT / 'ohos-sdk/core'

    def archive_fixture(self, change=None, runtime=False, license_mode="exact", module_change=None, missing_module=False):
        package = json.loads((self.source / 'oh-package.json5').read_text())
        package['compatibleSdkVersion'] = 14
        if change:
            change(package)
        files = {'oh-package.json5': json.dumps(package).encode()}
        module = {'app': {'minAPIVersion': 50002014, 'targetAPIVersion': 60002022}}
        if module_change:
            module_change(module['app'])
        if not missing_module:
            files['src/main/module.json'] = json.dumps(module).encode()
        if license_mode != 'missing':
            files['LICENSE'] = {'exact': (self.source / 'LICENSE').read_bytes(), 'empty': b'', 'altered': b'wrong license'}.get(license_mode, b'')
        for file in [self.source / 'Index.ets', *self.source.glob('src/main/ets/*.ets')]:
            files[file.relative_to(self.source).as_posix()] = file.read_bytes()
        if runtime:
            files['libs/arm64-v8a/libkotlin.so'] = b'fixture'
        with tarfile.open(self.archive, 'w:gz') as har:
            for name, data in files.items():
                info = tarfile.TarInfo('package/' + name)
                info.size = len(data)
                har.addfile(info, io.BytesIO(data))
        return self.archive

    def test_exact_source_and_metadata_are_accepted(self):
        self.assertEqual(len(verifier.verify(self.archive_fixture(), self.source)), 64)

    def test_missing_license_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'LICENSE'):
            verifier.verify(self.archive_fixture(license_mode='missing'), self.source)

    def test_empty_license_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'LICENSE'):
            verifier.verify(self.archive_fixture(license_mode='empty'), self.source)

    def test_altered_license_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'LICENSE'):
            verifier.verify(self.archive_fixture(license_mode='altered'), self.source)

    def test_license_metadata_drift_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'license'):
            verifier.verify(self.archive_fixture(lambda package: package.update(license='MIT')), self.source)

    def test_missing_hvigor_metadata_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'API14'):
            verifier.verify(self.archive_fixture(lambda package: package.pop('compatibleSdkVersion')), self.source)

    def test_higher_package_minimum_is_rejected(self):
        for api in (20, 22):
            with self.subTest(api=api), self.assertRaisesRegex(ValueError, 'API14'):
                verifier.verify(self.archive_fixture(lambda package: package.update(compatibleSdkVersion=api)), self.source)

    def test_wrong_generated_minimum_or_target_is_rejected(self):
        for change in (lambda app: app.update(minAPIVersion=60000020),
                       lambda app: app.update(minAPIVersion=60002022),
                       lambda app: app.update(targetAPIVersion=50002014),
                       lambda app: app.pop('minAPIVersion')):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'API14 minimum'):
                verifier.verify(self.archive_fixture(module_change=change), self.source)

    def test_missing_generated_module_metadata_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'generated API14'):
            verifier.verify(self.archive_fixture(missing_module=True), self.source)

    def test_dependency_drift_and_embedded_runtime_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'dependencies'):
            verifier.verify(self.archive_fixture(lambda package: package.update(dependencies={})), self.source)
        with self.assertRaisesRegex(ValueError, 'Kotlin runtime'):
            verifier.verify(self.archive_fixture(runtime=True), self.source)


if __name__ == '__main__':
    unittest.main()
