#!/usr/bin/env python3
"""시연용 악보 데이터 만들기: 사진 악보(주를 찾는 모든 자들이)를 눈으로 읽어 옮긴 MusicXML 생성기.
   실행:  python3 demo/make_demo.py   →  demo/seek-the-lord.musicxml
   음표는 "음이름옥타브:길이|가사" 로 적어요.  길이: s=16분 e=8분 e.=점8분 q=4분 q.=점4분 h=2분 h.=점2분 w=온음표
   r:길이 = 쉼표, 끝에 ~ = 다음 음과 붙임줄, # = 올림표(조표에 있는 올림표도 적어요), 끝에 * = 악보에 임시표 표시
   코드는 "이름@위치" (위치: 16분음표 단위, 한 박 = 4).  틀린 음은 아래 표에서 고치고 다시 실행하세요."""
import re, sys, os
from xml.sax.saxutils import escape

DIV = 4  # 4분음표 = 4 (16분음표 = 1)
DUR = {'s': 1, 'e': 2, 'e.': 3, 'q': 4, 'q.': 6, 'h': 8, 'h.': 12, 'w': 16}
TYPE = {1: '16th', 2: 'eighth', 3: 'eighth', 4: 'quarter', 6: 'quarter', 8: 'half', 12: 'half', 16: 'whole'}
DOT = {3, 6, 12}

R = 'r:w'  # 온쉼표
# (음표들, 코드들, 옵션)  옵션: rehearsal, words, left, right, key(조표 바꿈), pickup
M = []
def m(notes, chords='', **opt):
    M.append(dict(notes=notes.split(), chords=chords.split(), **opt))

# ───── 1쪽: verse ─────
m('D4:s|주 D4:s|를', '', pickup=True, rehearsal='verse', key=1, tempo=84)
m('B4:e|찾 B4:e|는 A4:e|모 A4:e|든 G4:e|자 G4:s|들 F#4:s|이~ F#4:e r:s F#4:s|주', 'G@0 D/F#@8', left='repeat')
m('E4:e|로 E4:e|말 E4:e|미 E4:s|암 D4:s|아~ D4:q r:e D4:s|기 D4:s|뻐', 'C@0 G/B@8')
m('E4:e|하 G4:e|고 G4:e|즐 G4:e|거 A4:e|워 G4:s|하 G4:s|게~ G4:e r:e', 'Cmaj7@0 G/B@8 Bb7(13)@12')
m('E4:q|하 G4:e.|시 A4:s|며 r:e D4:s|주 D4:s|의 D4:s|구 E4:s|원 G4:e|을', 'Am7@0 Cmaj7@4 C/D@8')
m('B4:e|사 B4:e|랑 A4:e|하 A4:e|는 G4:e|자 G4:s|들 F#4:s|이~ F#4:e r:s F#4:s|항', 'G@0 D@8')
m('E4:e|상 E4:e|말 E4:e|하 E4:s|기 D4:s|를~ D4:q r:e D4:s|하 D4:s|나', 'C@0 G/B@8')
m('E4:e|님 G4:e|은 A4:e|위 G4:e|대 D5:e|하 B4:s|시 A4:s|다^ G4:q$', 'Cmaj7@0 Bm7@8 Em7@12')
m('E4:s|하 G4:e.|게 G4:e|하 F#4:s|소 G4:s|서~ G4:q r:e D4:s|주 D4:s|를', 'Am7@0 C/D7@4 G@8', ending=1, right='repeat')
m('E4:s|하 G4:e.|게 A4:e|하 G4:s|소 G4:s|서~ G4:e r:e G4:e|주 A4:e|는', 'Am7@0 C/D7@4 G@8', ending=2)
# ───── chorus ─────
m('B4:q|나 D4:e.|의 D#4*:s|도~ D#4:e C5:e|움 B4:e|나 A4:e|를', 'G@0 B/F#@8', rehearsal='chorus')
m('A4:e|건 G4:e|지 G4:e|시 A4:s|는 B4:s|이~ B4:q r:e G4:s|여 G4:s|호', 'Em7@0 Dm7@8 G7@12')
m('E4:e|와 G4:e|여 r:e G4:e|지 A4:e|체 G4:s|말 G4:s|고 r:e G4:e|내', 'C@0 G/B@8')
m('E4:e|게 F#4:s|임 G4:s|하~ G4:s A4:e|소 A4:s|서~ A4:e r:e G4:e|가 A4:e|난', 'Am7@0 D7@8')
m('B4:q|하 D4:e.|고 D#4*:s|궁~ D#4:e C5:e|핍 B4:e|한 A4:e|내', 'G@0 B/F#@8')
m('A4:e|마 G4:e|음 G4:e|가 A4:s|운 B4:s|데~ B4:q r:e G4:s|여 G4:s|호', 'Em7@0 Dm7@8 G7@12')
m('E4:e|와 G4:e|여 r:e G4:e|속 A4:e|히 G4:s|임 F#4:s|하~ F#4:e G4:e|소', 'C@0 D7@8')
m('G4:h.|서 r:q', 'G@0 D/F#@4 Em7@8 D@11 C@14')
m(R)
m(R, 'G@0 D/F#@4 Em7@8 D@11 C@14')
m(R, right='double')
# ───── interlude ─────
m(R, 'G@0 B/F#@8', rehearsal='interlude')
m(R, 'Em7@0 Dm7@8 G@12')
m(R, 'C@0 G/B@8')
m(R, 'Am7@0 D7@8')
# ───── 2쪽: interlude 이어서 → A키 ─────
m(R, 'G@0 B/F#@8')
m(R, 'Em7@0 D#dim@4 Dm7@8 C#dim@12')
m(R, 'C@0 D7@8')
m('r:h r:q A4:e|주 B4:e|는', 'G@0 E7@8', rehearsal='G key → A key', right='double')
# A키 chorus
m('C#5:q|나 E4:e.|의 E#4*:s|도~ E#4:e D5:e|움 C#5:e|나 B4:e|를', 'A@0', key=3)
m('B4:e|건 A4:e|지 A4:e|시 B4:s|는 C#5:s|이~ C#5:q r:e A4:s|여 A4:s|호', 'Em7@8 D#dim@12')
m('F#4:e|와 A4:e|여 r:e A4:e|지 B4:e|체 A4:s|말 A4:s|고 r:e A4:e|내', 'D@0')
m('F#4:e|게 G#4:s|임 A4:s|하~ A4:s B4:e|소 B4:s|서~ B4:e r:e A4:e|가 B4:e|난', 'Bm7@0 A/C#@2 D@4 B/D#@5 E7@8')
m('C#5:q|하 E4:e.|고 E#4*:s|궁~ E#4:e D5:e|핍 C#5:e|한 B4:e|내', 'A@0 C#/G#@8')
m('B4:e|마 A4:e|음 A4:e|가 G#4:s|운 A4:s|데~ A4:q r:e A4:s|여 A4:s|호', 'F#m7@0 Em7@8 A7@12')
m('F#4:e|와 A4:e|여 r:e A4:e|속 B4:e|히 A4:s|임 G#4:s|하~ G#4:e A4:e|소', 'D@0 E7@8')
m('A4:h.|서 A4:e|주 B4:e|는', 'A@0')
m('C#5:q|나 E4:e.|의 E#4*:s|도~ E#4:e D5:e|움 C#5:e|나 B4:e|를', 'A@0 C#/G#@8')
m('B4:e|건 A4:e|지 A4:e|시 B4:s|는 C#5:s|이~ C#5:q r:e A4:s|여 A4:s|호', 'F#m7@0 Em7@8 A7@12')
m('F#4:e|와 A4:e|여 r:e A4:e|지 B4:e|체 A4:s|말 A4:s|고 r:e A4:e|내', 'D@0 A/C#@8')
m('F#4:e|게 G#4:s|임 A4:s|하~ A4:s B4:e|소 B4:s|서~ B4:e r:e A4:e|가 B4:e|난', 'Bm7@0 E7@8')
m('C#5:q|하 E4:e.|고 E#4*:s|궁~ E#4:e D5:e|핍 C#5:e|한 B4:e|내', 'A@0 C#/G#@8')
m('B4:e|마 A4:e|음 A4:e|가 G#4:s|운 A4:s|데~ A4:q r:e A4:s|여 A4:s|호', 'F#m7@0 Fdim@4 Em7@8 D#dim@12')
m('F#4:e|와 A4:e|여 r:e A4:e|속 B4:e|히 A4:s|임 G#4:s|하~ G#4:e A4:e|소', 'D@0 E7@8')
m('A4:h|서 r:q r:e A4:s|여 A4:s|호', 'A@0 F#m7@8')
m('F#4:e|와 A4:e|여 r:e A4:e|속 B4:e|히 A4:s|임 G#4:s|하~ G#4:e A4:e|소', 'D@0 E7@8')
m('A4:h|서 r:q r:e A4:s|여 A4:s|호', 'A/C#@0 F#m7@8')
m('F#4:e|와 A4:e|여 r:e A4:e|속 B4:e|히 A4:s|임 G#4:s|하~ G#4:e A4:e|소', 'Bm7@0 E7@12')
m('A4:h.|서 r:q', 'A@0 E/G#@4 F#m7@8 E@11 D@14')
m(R)
m(R, 'A@0 E/G#@4 F#m7@8 E@11 D@14')
m(R, right='final')

# ───────────────────────── 변환 ─────────────────────────
STEPS = 'CDEFGAB'
def parse_note(tok):
    """'F#4:e|가사~^$' → dict"""
    t = tok
    lyr = None
    if '|' in t:
        t, lyr = t.split('|', 1)
    flags = ''
    # 가사 뒤나 길이 뒤에 붙은 표시(~ ^ $)를 모은다
    while t and t[-1] in '~^$*':
        flags += t[-1]; t = t[:-1]
    while lyr and lyr[-1] in '~^$':
        flags += lyr[-1]; lyr = lyr[:-1]
    p, d = t.split(':')
    while d and d[-1] in '~^$*':
        flags += d[-1]; d = d[:-1]
    n = dict(dur=DUR[d], lyric=lyr, tie='~' in flags, slur_start='^' in flags, slur_stop='$' in flags)
    if p == 'r':
        n['rest'] = True
    else:
        mm = re.match(r'^([A-G])(#|b)?(\d)(\*)?$', p + ('*' if '*' in flags else ''))
        n['step'], n['alter'], n['oct'], n['acc'] = mm.group(1), {'#': 1, 'b': -1, None: 0}[mm.group(2)], mm.group(3), bool(mm.group(4))
    return n

def chord_xml(name, offset):
    mm = re.match(r'^([A-G])(#|b)?([^/]*)(?:/(.+))?$', name)
    step, acc, q, tail = mm.groups()
    kinds = {'': ('major', ''), 'm7': ('minor-seventh', 'm7'), 'maj7': ('major-seventh', 'maj7'), '7': ('dominant', '7'),
             'dim': ('diminished', 'dim'), '7(13)': ('dominant', '7(13)')}
    kind, text = kinds[q]
    bstep = bacc = None
    if tail:
        bm = re.match(r'^([A-G])(#|b)?$', tail)
        if bm: bstep, bacc = bm.groups()
        else: text = text + '/' + tail   # 'C/D7' 처럼 베이스 뒤에 글자가 붙은 코드는 글자 그대로
    x = '<harmony><root><root-step>%s</root-step>' % step
    if acc: x += '<root-alter>%d</root-alter>' % {'#': 1, 'b': -1}[acc]
    x += '</root><kind text="%s">%s</kind>' % (text, kind)
    if bstep:
        x += '<bass><bass-step>%s</bass-step>' % bstep
        if bacc: x += '<bass-alter>%d</bass-alter>' % {'#': 1, 'b': -1}[bacc]
        x += '</bass>'
    return x + '</harmony>'

def beams(evs):
    """같은 박 안의 8분·16분음표를 이어 주고, 8분음표만 있는 이웃한 두 박은 한 묶음으로 합쳐요"""
    groups, cur = [], []
    for e in evs:
        ok = (not e.get('rest')) and e['dur'] <= 3
        if ok and cur and cur[-1]['on'] // 4 == e['on'] // 4 and cur[-1]['on'] + cur[-1]['dur'] == e['on']:
            cur.append(e)
        else:
            if cur: groups.append(cur)
            cur = [e] if ok else []
    if cur: groups.append(cur)
    merged = []
    for g in groups:
        if merged:
            p = merged[-1]
            if all(x['dur'] == 2 for x in p + g) and p[-1]['on'] + p[-1]['dur'] == g[0]['on'] and p[0]['on'] // 8 == g[0]['on'] // 8:
                p.extend(g); continue
        merged.append(g)
    for g in merged:
        if len(g) < 2: continue
        for i, e in enumerate(g):
            e.setdefault('beam', {})[1] = 'begin' if i == 0 else ('end' if i == len(g) - 1 else 'continue')
        i = 0
        while i < len(g):
            if g[i]['dur'] != 1: i += 1; continue
            j = i
            while j + 1 < len(g) and g[j + 1]['dur'] == 1: j += 1
            if j > i:
                for k in range(i, j + 1):
                    g[k]['beam'][2] = 'begin' if k == i else ('end' if k == j else 'continue')
            else:
                g[i]['beam'][2] = 'forward hook' if i == 0 else 'backward hook'
            i = j + 1


VALID = set(DUR.values())
def split_for_chords(evs, offs):
    """코드가 음표 한가운데에 놓이면 쉼표는 그 자리에서 나누고, 긴 음표(2분 이상)는 붙임줄로 4분 단위로 나눠요
       (MusicXML 코드는 음표 앞에만 놓을 수 있어서, 그래야 코드 글자가 제 박자에 그려져요)"""
    for off in offs:
        for i, e in enumerate(evs):
            if e['on'] < off < e['on'] + e['dur']:
                cut = off
                if not e.get('rest'):
                    if e['dur'] < 8: break
                    cut = round(off / 4) * 4
                    if not (e['on'] < cut < e['on'] + e['dur']): break
                a, b = cut - e['on'], e['on'] + e['dur'] - cut
                if a not in VALID or b not in VALID: break
                n2 = dict(e); n2['on'] = cut; n2['dur'] = b; n2['lyric'] = None
                e['dur'] = a
                if not e.get('rest'): e['tie'] = True
                evs.insert(i + 1, n2)
                break

def measure_xml(idx, ms):
    evs, t = [], 0
    for tok in ms['notes']:
        n = parse_note(tok); n['on'] = t; t += n['dur']; evs.append(n)
    want = 2 if ms.get('pickup') else 16
    assert t == want, (idx + 1, t, ms['notes'])
    split_for_chords(evs, [int(c.rsplit('@', 1)[1]) for c in ms['chords']])
    # 붙임줄: 다음 음에 stop 표시
    for i, e in enumerate(evs):
        if e['tie']:
            nx = next(x for x in evs[i + 1:] if not x.get('rest'))
            assert (nx['step'], nx['alter'], nx['oct']) == (e['step'], e['alter'], e['oct']), (idx + 1, e, nx)
            nx['tie_stop'] = True
    beams(evs)
    # 코드: 그 시각 이하에서 가장 가까운 음표 앞에 둬요
    ch = {}
    for c in ms['chords']:
        name, off = c.rsplit('@', 1); off = int(off)
        near = [x for x in evs if abs(x['on'] - off) <= 1]
        e = min(near, key=lambda x: abs(x['on'] - off)) if near else max((x for x in evs if x['on'] <= off), key=lambda x: x['on'])
        ch.setdefault(id(e), []).append((0, name))
    out = []
    num = 0 if ms.get('pickup') else idx
    out.append('<measure number="%d"%s>' % (num, ' implicit="yes"' if ms.get('pickup') else ''))
    # 왼쪽 마디선(반복·volta)
    left = ''
    if ms.get('left') == 'repeat': left += '<bar-style>heavy-light</bar-style>'
    if ms.get('ending'): left += '<ending number="%d" type="start">%d.</ending>' % (ms['ending'], ms['ending'])
    if ms.get('left') == 'repeat': left += '<repeat direction="forward"/>'
    if left: out.append('<barline location="left">%s</barline>' % left)
    if idx == 0 or 'key' in ms:
        a = '<attributes>'
        if idx == 0: a += '<divisions>%d</divisions>' % DIV
        a += '<key><fifths>%d</fifths></key>' % ms.get('key', 1)
        if idx == 0: a += '<time><beats>4</beats><beat-type>4</beat-type></time><clef><sign>G</sign><line>2</line></clef>'
        out.append(a + '</attributes>')
    if ms.get('tempo'):
        out.append('<direction placement="above"><direction-type><metronome><beat-unit>quarter</beat-unit><per-minute>%d</per-minute></metronome></direction-type><sound tempo="%d"/></direction>' % (ms['tempo'], ms['tempo']))
    if ms.get('rehearsal'):
        out.append('<direction placement="above"><direction-type><rehearsal enclosure="rectangle">%s</rehearsal></direction-type></direction>' % escape(ms['rehearsal']))
    for e in evs:
        for off, name in ch.get(id(e), []):
            out.append(chord_xml(name, off))
        x = '<note>'
        if e.get('rest'):
            x += '<rest measure="yes"/>' if (e['dur'] == 16 and len(evs) == 1) else '<rest/>'
        else:
            x += '<pitch><step>%s</step>%s<octave>%s</octave></pitch>' % (e['step'], '<alter>%d</alter>' % e['alter'] if e['alter'] else '', e['oct'])
        x += '<duration>%d</duration>' % e['dur']
        if e.get('tie_stop'): x += '<tie type="stop"/>'
        if e['tie']: x += '<tie type="start"/>'
        x += '<voice>1</voice>'
        if not (e.get('rest') and e['dur'] == 16 and len(evs) == 1):
            x += '<type>%s</type>' % TYPE[e['dur']] + ('<dot/>' if e['dur'] in DOT else '')
        if e.get('acc'): x += '<accidental>%s</accidental>' % ('sharp' if e['alter'] > 0 else 'flat')
        for lv, v in sorted(e.get('beam', {}).items()):
            x += '<beam number="%d">%s</beam>' % (lv, v)
        nt = ''
        if e.get('tie_stop'): nt += '<tied type="stop"/>'
        if e['tie']: nt += '<tied type="start"/>'
        if e['slur_start']: nt += '<slur type="start" number="1"/>'
        if e['slur_stop']: nt += '<slur type="stop" number="1"/>'
        if nt: x += '<notations>%s</notations>' % nt
        if e['lyric']:
            x += '<lyric number="1"><syllabic>single</syllabic><text>%s</text></lyric>' % escape(e['lyric'])
        out.append(x + '</note>')
    right = ''
    r = ms.get('right')
    if r == 'repeat': right = '<bar-style>light-heavy</bar-style><ending number="1" type="stop"/><repeat direction="backward"/>'
    elif r == 'double': right = '<bar-style>light-light</bar-style>'
    elif r == 'final': right = '<bar-style>light-heavy</bar-style>'
    elif ms.get('ending') == 2: right = '<ending number="2" type="discontinue"/>'
    if right: out.append('<barline location="right">%s</barline>' % right)
    out.append('</measure>')
    return ''.join(out)

def build():
    head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<score-partwise version="3.1"><work><work-title>주를 찾는 모든 자들이</work-title></work>'
            '<movement-title>Those Who Seek the Lord</movement-title>'
            '<identification><creator type="composer">팀 러브워십 (시연용으로 사진 악보를 옮긴 데이터)</creator></identification>'
            '<part-list><score-part id="P1"><part-name print-object="no">Melody</part-name></score-part></part-list><part id="P1">')
    # 마디 번호: 못갖춘마디 0, 나머지 1부터
    body = []
    n = 0
    for i, ms in enumerate(M):
        if not ms.get('pickup'): n += 1
        body.append(measure_xml(n if not ms.get('pickup') else 0, ms) if i else measure_xml(0, ms))
    return head + ''.join(body) + '</part></score-partwise>\n'

if __name__ == '__main__':
    x = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seek-the-lord.musicxml')
    open(out, 'w', encoding='utf-8').write(x)
    from lxml import etree; etree.fromstring(x.encode('utf-8'))
    print('ok', len(M), '마디', len(x), 'bytes')
