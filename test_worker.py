import json
import unittest
import worker


class WorkerTests(unittest.TestCase):
    def setUp(self):
        self.task = {'version': 1, 'id': 'demo', 'jobs': ['demo_hash', 'demo_count']}

    def raw(self, **changes):
        return json.dumps(dict(self.task, **changes)).encode()

    def test_valid(self):
        raw = self.raw()
        result = worker.execute(raw, worker.digest(raw))
        self.assertEqual(result['results'][0]['result']['sha256'], 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')
        self.assertEqual(result['results'][1]['result']['items'], 3)

    def test_denied(self):
        for raw in (self.raw(jobs=['shell']), self.raw(jobs=['demo_hash', 'demo_hash']), self.raw(path='x'), self.raw(version=True), self.raw(id='../x'), b'{"version":1,"version":1}', b' '*4097):
            with self.subTest(raw=raw[:80]), self.assertRaises(ValueError):
                worker.execute(raw, worker.digest(raw))

    def test_approval(self):
        with self.assertRaises(ValueError):
            worker.execute(self.raw(), 'wrong')


if __name__ == '__main__':
    unittest.main()
