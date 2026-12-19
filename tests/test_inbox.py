import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile
import struct
import zlib

CLI = Path(__file__).resolve().parents[1] / 'tools/dauba-inbox'


def png():
    def chunk(name, data):
        return struct.pack('>I', len(data)) + name + data + struct.pack('>I', zlib.crc32(name + data))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', 1, 1, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(b'\x00\xff\xff\xff')) + chunk(b'IEND', b'')


def packet(extra=None, metadata=None):
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w') as z:
        z.writestr('screen.png', png())
        z.writestr('screen-annotated.png', png())
        z.writestr('screen.md', '# Synthetic test')
        z.writestr('screen.json', json.dumps(metadata if metadata is not None else {
            'version': 1, 'width': 1, 'height': 1, 'coordinateSpace': 'original-image-pixels',
            'nextNoteId': 0, 'strokes': [], 'notes': []}))
        if extra:
            z.writestr(extra, 'bad')
    return out.getvalue()


class InboxTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        config = self.root / 'projects.json'
        config.write_text(json.dumps({'dauba': '/test/dauba', 'kiwoun': '/test/kiwoun'}))
        self.env = dict(os.environ, DAUBA_INBOX=str(self.root / 'inbox'), DAUBA_PROJECTS=str(config))

    def run_cli(self, *args, data=b'', ok=True):
        r = subprocess.run([str(CLI), *args], input=data, capture_output=True, env=self.env)
        self.assertEqual(r.returncode == 0, ok, r.stderr.decode())
        return json.loads(r.stdout) if ok else None

    def test_receive_retry_and_review(self):
        data = packet()
        receipt = self.run_cli('receive', 'dauba', data=data)
        self.assertEqual(receipt, self.run_cli('receive', 'dauba', data=data))
        entries = self.run_cli('list', 'dauba')
        self.assertEqual(len(entries), 1)
        self.assertFalse(entries[0]['reviewed'])
        folder = Path(entries[0]['path'])
        self.assertEqual((folder / 'packet.zip').read_bytes(), data)
        self.assertEqual((folder / 'screen.png').read_bytes(), png())
        self.assertEqual(self.run_cli('list', 'kiwoun'), [])
        self.run_cli('review', 'dauba', receipt['packet_id'])
        self.assertTrue(self.run_cli('list', 'dauba')[0]['reviewed'])
        self.assertEqual(receipt, self.run_cli('receive', 'dauba', data=data))
        self.assertTrue(self.run_cli('list', 'dauba')[0]['reviewed'])

    def test_rejections_leave_no_receipt(self):
        for data in (packet('../outside'), packet(metadata={}), b'broken zip'):
            self.run_cli('receive', 'dauba', data=data, ok=False)
        self.run_cli('receive', '../other', data=packet(), ok=False)
        self.run_cli('review', 'dauba', '../outside', ok=False)
        self.assertEqual(self.run_cli('list', 'dauba'), [])
        self.assertFalse((self.root / 'outside').exists())


if __name__ == '__main__':
    unittest.main()
