#!/usr/bin/env python3
"""Records Urdu text in the course's one male voice.
   python3 tools/voice.py                      records every word and sentence in tools/content that has no recording yet
   python3 tools/voice.py --again "یہ گھر ہے۔"   records that text again
   python3 tools/voice.py --use FILE.mp3 "گھر"   uses your own recording for that text (for example, a teacher's voice)
   Then run  python3 tools/build.py
   Needs ffmpeg and:  pip install piper-tts onnx numpy
   The voice mixes two free Piper voices, downloaded the first time: hi_IN-rohan (75%) and ur_PK-fasih (25%).
   Every new Urdu word must also be in tools/content/lexicon.txt with its roman spelling, because that decides how it is said."""
import hashlib, json, os, re, shutil, subprocess, sys, tarfile, unicodedata, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
CACHE = os.path.expanduser('~/.cache/urdu-pictures-voice'); URL = 'https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-%s-medium.tar.bz2'
import parse, phon
INDEX = os.path.join(HERE, 'voice-index.json')
def model():
    out = os.path.join(CACHE, 'course-2.onnx')
    if not os.path.exists(out):
        import numpy as np, onnx; from onnx import numpy_helper as h
        os.makedirs(CACHE, exist_ok=True); got = {}
        for v in ('hi_IN-rohan', 'ur_PK-fasih'):
            t = os.path.join(CACHE, v + '.tar.bz2'); print('Downloading', v); urllib.request.urlretrieve(URL % v, t)
            with tarfile.open(t) as z: z.extractall(CACHE, filter='data')
            got[v] = os.path.join(CACHE, f'vits-piper-{v}-medium', f'{v}-medium.onnx')
        a, b = onnx.load(got['hi_IN-rohan']), {i.name: h.to_array(i) for i in onnx.load(got['ur_PK-fasih']).graph.initializer}
        for i in a.graph.initializer:
            x, y = h.to_array(i), b.get(i.name)
            if y is not None and y.shape == x.shape and x.dtype == np.float32 and x.size > 1: i.CopyFrom(h.from_array((.75 * x + .25 * y).astype('float32'), i.name))
        a.graph.output.append(onnx.helper.make_tensor_value_info(next(n for n in a.graph.node if n.op_type == 'Ceil').output[0], onnx.TensorProto.FLOAT, None)) # also gives the length of each sound
        onnx.save(a, out); shutil.copy(got['ur_PK-fasih'] + '.json', out + '.json')
    try: from piper_tts import PiperVoice
    except ImportError: from piper import PiperVoice
    return PiperVoice.load(out)
def flat(s): # compares two spellings of the same sounds
    s = re.sub('[ˈˌː. ]', '', unicodedata.normalize('NFD', s)); s = re.sub('[ʌəɐ]', 'a', s)
    return s.replace('ɔ', 'o').replace('aʊ', 'o').replace('ʂ', 's').replace('ɛ\u0303', 'e\u0303').replace('w', 'ʋ')
def sounds(v, text): # the voice's own reading of a word where it agrees with the lexicon, the lexicon's where it does not
    out = ''
    for t in re.findall(r'[۔؟،!:]|[^\s۔؟،!:()]+', text):
        if t in '۔؟،!:': out += {'۔': '.', '؟': '?', '،': ',', '!': '!', ':': ','}[t]; continue
        if t not in phon.LEX: sys.exit(f'Add "{t}" to tools/content/lexicon.txt first: the word, its roman spelling, its meaning.')
        mine = phon.ipa(phon.LEX[t][0]); own = '' if t == 'ﷺ' else ''.join(sum(v.phonemize(t), []))
        out += (' ' if out else '') + (own if own and flat(own) == flat(mine) else mine)
    out = re.sub('\u0303(ː?)(?=[kɡcɟʈɖtdpbs])', r'\1n', unicodedata.normalize('NFD', out)) # آنکھ and دانت: the voice says the nasal sound better as an n here
    return out if out[-1] in '.?!' else out + '.'
def run(v, ids, ls, ns, nw):
    import numpy as np
    a, d = v.session.run(None, {'input': np.array([ids], 'int64'), 'input_lengths': np.array([len(ids)], 'int64'), 'scales': np.array([ns, ls, nw], 'float32')})
    return np.asarray(a, 'float32').ravel(), np.asarray(d).ravel()
def word(v, ph): # a word on its own comes out drawn out, so it is said three times in a row and the middle one is kept
    import numpy as np
    m, ids, tag = v.config.phoneme_id_map, [], []
    for s, k in [('^', 9)] + [(c, k) for k in range(3) for c in list(ph) + [(k, ', ')] for c, k in ([(c, k)] if isinstance(c, str) else [(x, 10 + c[0]) for x in c[1]] if c[0] < 2 else [('.', 12)])] + [('$', 9)]:
        if s in m: ids += list(m[s]) + ([] if s == '$' else list(m['_'])); tag += [k] * (len(ids) - len(tag))
    a, d = run(v, ids, 1.05, .4, .45); hop = len(a) / d.sum(); e = np.concatenate([[0], np.cumsum(d)]) * hop; at = lambda k: [i for i, x in enumerate(tag) if x == k]
    def quiet(lo, hi): # the quietest moment in the pause
        lo, hi = int(max(0, lo)), int(min(len(a), hi)); return (lo + hi) // 2 if hi - lo < 440 else lo + 110 * int(np.argmin([abs(a[i:i + 220]).mean() for i in range(lo, hi - 220, 110)])) + 110
    one = at(1); return a[quiet(e[at(10)[0]], e[one[0]] + 200):quiet(e[one[-1] + 1] - 200, e[at(11)[-1] + 1])]
def record(v, text):
    import numpy as np
    ph = sounds(v, text); a = run(v, v.phonemes_to_ids(list(ph)), 1.16, .45, .5)[0] if ' ' in text else word(v, ph.rstrip('.?!'))
    i = np.where(abs(a) > abs(a).max() * .012)[0]; a = a[max(0, i[0] - 1300):i[-1] + 2600]
    a = np.concatenate([np.zeros(1100, 'float32'), a, np.zeros(1700, 'float32')])
    return subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', '22050', '-ac', '1', '-i', '-', '-af', 'highpass=f=65,treble=g=2.5:f=3800,dynaudnorm=f=250:g=5:p=0.85:m=6,alimiter=limit=0.93', '-c:a', 'libmp3lame', '-b:a', '40k', '-f', 'mp3', '-'], input=a.tobytes(), capture_output=True, check=True).stdout
def keep(index, text, mp3):
    n = hashlib.sha1(mp3).hexdigest()[:10]; open(os.path.join(ROOT, 'audio', n + '.mp3'), 'wb').write(mp3); index[text] = n
if __name__ == '__main__':
    index = json.load(open(INDEX, encoding='utf-8')); arg = sys.argv[1:]
    if arg[:1] == ['--use']: keep(index, arg[2], open(arg[1], 'rb').read())
    else:
        texts = [arg[1]] if arg[:1] == ['--again'] else [t for t in dict.fromkeys([re.sub('[⟦⟧]', '', x['u']) for u in parse.units for x in u['w'] + u['s']] + list(phon.LEX)) if t not in index]
        v = model() if texts else None
        for t in texts: keep(index, t, record(v, t)); print('Recorded', t)
    json.dump(index, open(INDEX, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print('Now run: python3 tools/build.py')
