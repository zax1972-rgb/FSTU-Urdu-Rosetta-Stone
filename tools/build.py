#!/usr/bin/env python3
"""Turns tools/content into the files the app reads: course.js, files.json, sw.js's version and the one-file offline copy.
   Run:  python3 tools/build.py            (after changing a lesson, word, tip or picture)
   New Urdu text also needs a recording first: see tools/voice.py."""
import base64, hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import parse, phon
p = lambda *a: os.path.join(ROOT, *a)
rd = lambda f, m='r': open(f, m, **({} if 'b' in m else {'encoding': 'utf-8'})).read()
sha = lambda b, n=8: hashlib.sha1(b).hexdigest()[:n]
voice = json.loads(rd(p('tools', 'voice-index.json')))          # Urdu text -> recording
clean = lambda t: re.sub('[⟦⟧]', '', t)
emo = json.loads(rd(p('tools', 'emoji.json')))
assert not parse.bad, ('pictures missing from pics/', parse.bad)
units, lost = [], []
def rec(t):
    a = voice.get(clean(t))
    if not a: lost.append(clean(t))
    return a or ''
for u in parse.units:
    units.append({'id': u['id'], 'en': u['en'], 'ur': u['ur'], 'st': u['st'], 'tips': u['tips'],
                  'w': [{**w, 'a': rec(w['u'])} for w in u['w']], 's': [{k: v for k, v in s.items() if k != 'v'} | {'a': rec(s['u'])} for s in u['s']]})
lex = {t: [phon.disp(r), g, voice.get(t, '')] for t, (r, g) in phon.LEX.items()}
if lost: print('No recording yet for:', lost)
# pictures that are really used
need = {'e-1f447', 'e-1f4cd', 'e-1f552', 'e-1f4a1', 'e-1f464', 'e-1f449', 'e-1f6e0', 'e-1f522', 'eat', 'key', 'house', 'chair', 'book'} | parse.pics | {'e-' + emo[e] for e in parse.emo}
gone = [n for n in need if not os.path.exists(p('pics', n + '.webp'))]; assert not gone, gone
for f in os.listdir(p('pics')):
    if f[:-5] not in need: os.remove(p('pics', f))
ph = {n: sha(rd(p('pics', n + '.webp'), 'rb'), 6) for n in sorted(need)}
used = {x['a'] for u in units for x in u['w'] + u['s']} | {v[2] for v in lex.values()}; used.discard('')
for f in os.listdir(p('audio')):
    if f[:-4] not in used: os.remove(p('audio', f))
files = [[f'pics/{n}.webp?{h}', os.path.getsize(p('pics', n + '.webp'))] for n, h in ph.items()] + [[f'audio/{a}.mp3', os.path.getsize(p('audio', a + '.mp3'))] for a in sorted(used)]
total = sum(n for _, n in files)
course = {'stages': parse.stages, 'units': units, 'lex': lex, 'emo': emo, 'ph': ph, 'bytes': total, 'single': 0}
js = lambda c: '/* Written by tools/build.py from tools/content. Change the content there, not here. */\nwindow.COURSE = ' + json.dumps(c, ensure_ascii=False, separators=(',', ':')) + ';\n'
# one file that holds everything, for a computer or USB stick
html, css = rd(p('index.html')), rd(p('style.css'))
css = re.sub(r'url\((fonts/[^)]+)\)', lambda m: 'url(data:font/woff2;base64,' + base64.b64encode(rd(p(m[1]), 'rb')).decode() + ')', css)
bundle = {**{f'pics/{n}': base64.b64encode(rd(p('pics', n + '.webp'), 'rb')).decode() for n in ph}, **{f'audio/{a}': base64.b64encode(rd(p('audio', a + '.mp3'), 'rb')).decode() for a in sorted(used)}}
def single(c):
    h = re.sub(r'<link rel="(?:manifest|preload|apple-touch-icon)"[^>]*>\n', '', html)
    h = h.replace('<link rel="icon" href="icon.svg" type="image/svg+xml">', '<link rel="icon" href="data:image/svg+xml;base64,' + base64.b64encode(rd(p('icon.svg'), 'rb')).decode() + '">')
    h = h.replace('<link rel="stylesheet" href="style.css">', '<style>' + css + '</style>')
    safe = lambda t: t.replace('</script', '<\\/script')
    return h.replace('<script src="course.js"></script>', '<script>' + safe(js(c)) + 'window.BUNDLE=' + json.dumps(bundle, separators=(',', ':')) + ';</script>').replace('<script src="pics.js"></script>', '<script>' + safe(rd(p('pics.js'))) + '</script>').replace('<script src="app.js"></script>', '<script>' + safe(rd(p('app.js'))) + '</script>')
course['single'] = len(single(course).encode())
open(p('offline', 'Urdu-in-Pictures.html'), 'w', encoding='utf-8').write(single(course))
open(p('course.js'), 'w', encoding='utf-8').write(js(course)); json.dump(files, open(p('files.json'), 'w'), separators=(',', ':'))
v = sha(b''.join(rd(p(f), 'rb') for f in ('index.html', 'style.css', 'course.js', 'pics.js', 'app.js', 'files.json', 'icon.svg')), 10)
sw = rd(p('sw.js')); open(p('sw.js'), 'w').write(re.sub(r"const V = '\w+'", f"const V = '{v}'", sw))
print(f"{len(units)} units, {len(ph)} pictures, {len(used)} recordings, {total / 1048576:.1f} MB to download, one-file copy {course['single'] / 1048576:.1f} MB, version {v}")
