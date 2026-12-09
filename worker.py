"""PEPE-01: local, explicitly approved, bounded task runner."""
import hashlib
import json
import re
import sys
from pathlib import Path


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate key')
        result[key] = value
    return result


def parse(raw):
    if len(raw) > 4096:
        raise ValueError('task too large')
    task = json.loads(raw, object_pairs_hook=unique)
    if type(task) is not dict or set(task) != {'version', 'id', 'jobs'}:
        raise ValueError('task fields')
    if type(task['version']) is not int or task['version'] != 1:
        raise ValueError('version')
    if type(task['id']) is not str or not re.fullmatch(r'[a-z0-9_-]{1,48}', task['id']):
        raise ValueError('id')
    jobs = task['jobs']
    if type(jobs) is not list or not 1 <= len(jobs) <= 2:
        raise ValueError('jobs')
    if any(type(job) is not str or job not in CATALOG for job in jobs) or len(set(jobs)) != len(jobs):
        raise ValueError('operation denied')
    return task


def demo_hash():
    return {'sha256': digest(b'abc'), 'bytes': 3}


def demo_count():
    return {'items': len(('alpha', 'beta', 'gamma'))}


CATALOG = {'demo_hash': demo_hash, 'demo_count': demo_count}


def execute(raw, approval):
    task = parse(raw)
    if approval != digest(raw):
        raise ValueError('approval mismatch')
    return {'version': 1, 'task': task['id'], 'task_sha256': digest(raw),
            'scope': 'synthetic fixtures only',
            'results': [{'operation': job, 'result': CATALOG[job]()} for job in task['jobs']]}


def main():
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python worker.py TASK.json RECEIPT.json')
    with Path(sys.argv[1]).open('rb') as source:
        raw = source.read(4097)
    task = parse(raw)
    print(json.dumps(task, indent=2))
    print('Task SHA256:', digest(raw))
    approval = input('Paste the displayed SHA256 to approve: ').strip()
    receipt = execute(raw, approval)
    with Path(sys.argv[2]).open('x', encoding='utf-8') as output:
        json.dump(receipt, output, indent=2, sort_keys=True)
        output.write('\n')


if __name__ == '__main__':
    main()
