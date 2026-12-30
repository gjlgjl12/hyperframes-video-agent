import json
import subprocess
import urllib.request

tok = None
for line in open('.env', encoding='utf-8'):
    if line.startswith('GITHUB_TOKEN='):
        tok = line.split('=', 1)[1].strip()
assert tok, 'GITHUB_TOKEN missing'
url = 'https://' + tok + '@github.com/gjlgjl12/hyperframes-video-agent.git'


def run(*args):
    r = subprocess.run(['git', *args], capture_output=True, text=True)
    print('git', ' '.join(args)[:80], '->', r.returncode)
    if r.returncode != 0:
        print(r.stdout[-400:])
        print(r.stderr[-400:])
    return r


run('add', '-A')
r = run('commit', '-m', 'feat: 教学微视频合集——高中物理《动量守恒》60s 与《TTS 和双工语音的区别》18s')
run('remote', 'remove', 'origin')
run('remote', 'add', 'origin', url)
run('push', '-u', 'origin', 'main', '--force')

h = {'Authorization': 'Bearer ' + tok, 'User-Agent': 'wb', 'Accept': 'application/vnd.github+json'}
d = json.load(urllib.request.urlopen(urllib.request.Request(
    'https://api.github.com/repos/gjlgjl12/hyperframes-video-agent/git/trees/main?recursive=1',
    headers=h), timeout=30))
paths = [t['path'] for t in d['tree']]
print('remote files:', len(paths))
print('mp4:', [p for p in paths if p.endswith('.mp4')])
print('.env present?', '.env' in paths)
repo = json.load(urllib.request.urlopen(urllib.request.Request(
    'https://api.github.com/repos/gjlgjl12/hyperframes-video-agent', headers=h), timeout=30))
print('repo:', repo['full_name'], '| public:', not repo['private'], '| size(KB):', repo['size'])
