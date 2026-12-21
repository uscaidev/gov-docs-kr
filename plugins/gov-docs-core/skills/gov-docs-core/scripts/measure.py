#!/usr/bin/env python3
"""공문서 초안을 눈대중으로 세지 않고 잰다.

분량(글자 수·예상 낭독 시간), 긴 문장, 남은 빈칸 표시를 재고,
"12월 24일(목)" 같은 날짜의 요일이 달력과 맞는지 검산한다.
--compare 를 주면 수정 전후 변경률과 숫자 보존 여부를 함께 낸다.

  python3 measure.py 초안.txt
  python3 measure.py 수정본.txt --compare 원문.txt
  python3 measure.py - < 초안.txt          (표준 입력)
  python3 measure.py 초안.txt --year 2027   (연도 없는 날짜의 기준 연도)
  python3 measure.py --selftest

표준 라이브러리만 쓴다 (Python 3.8 이상).
"""
import argparse
import datetime
import difflib
import re
import sys
from collections import Counter

PLACEHOLDER = re.compile(r'\[(?:삽입|확인 필요|현장 반영|붙임)[^\]]*\]')
NUMBER = re.compile(r'\d[\d,]*(?:\.\d+)?')
# 문장 경계: 마침표류 뒤 공백(날짜 "2026. 11." 은 제외), 빈 줄, 글머리표로 시작하는 새 줄.
# 낭독용 원고의 줄바꿈은 호흡 단위라 경계로 보지 않는다.
# "2026. 11. 19.(목)", "2026년 11월 19일(목)", "11월 19일(목요일)", "11. 19.(목)"
DATED = re.compile(r'(?:(\d{4})\s*[.년]\s*)?(?<!\d)(\d{1,2})\s*[.월]\s*(\d{1,2})\s*[.일]?\s*'
                   r'\(\s*([월화수목금토일])(?:요일)?\s*\)')
YEAR = re.compile(r'(?<!\d)((?:19|20)\d{2})\s*[.년]')
DAYS = '월화수목금토일'
BOUNDARY = re.compile(r'(?<=[^\d\s][.!?])\s+|\n\s*\n|\n(?=\s*(?:[□○◦•·\-*▪■]|\d+[.)]))')


def squash(text):
    return re.sub(r'\s+', '', text)


def sentences(text):
    return [re.sub(r'\s+', ' ', s).strip() for s in BOUNDARY.split(text) if s.strip()]


def mmss(seconds):
    seconds = int(round(seconds))
    return f'{seconds // 60}분 {seconds % 60:02d}초'


def measure(text, max_sentence=120):
    body = PLACEHOLDER.sub('', text)  # 빈칸 표시는 분량에서 뺀다
    with_spaces = len(re.sub(r'\s+', ' ', body).strip())
    sents = sentences(body)
    long_ones = sorted((s for s in sents if len(s) > max_sentence), key=len, reverse=True)
    return {
        'chars': with_spaces,
        'chars_no_space': len(squash(body)),
        'read_fast': with_spaces / 300 * 60,   # 1분 300자
        'read_slow': with_spaces / 250 * 60,   # 1분 250자
        'sentences': len(sents),
        'longest': max((len(s) for s in sents), default=0),
        'long': long_ones,
        'placeholders': Counter(PLACEHOLDER.findall(text)),
    }


def weekday_of(y, m, d):
    try:
        return DAYS[datetime.date(y, m, d).weekday()]
    except ValueError:
        return None  # 2월 30일처럼 없는 날짜


def check_weekdays(text, default_year=None):
    """날짜 옆 요일을 달력과 대조한다. 돌려주는 것: (검사한 수, 문제 목록, 가정한 연도 집합)."""
    problems, assumed, checked = [], set(), 0
    for m in DATED.finditer(text):
        shown = re.sub(r'\s+', ' ', m.group(0))
        month, day, written = int(m.group(2)), int(m.group(3)), m.group(4)
        checked += 1
        if m.group(1):
            actual = weekday_of(int(m.group(1)), month, day)
            if actual is None:
                problems.append(f'{shown} → 달력에 없는 날짜')
            elif actual != written:
                problems.append(f'{shown} → {actual}요일')
            continue
        # 연도가 없으면 앞에서 가장 가까운 연도, 없으면 --year, 그것도 없으면 올해로 본다.
        before = YEAR.findall(text[:m.start()])
        year = int(before[-1]) if before else (default_year or datetime.date.today().year)
        actual = weekday_of(year, month, day)
        if actual == written:
            if not before:
                assumed.add(year)
            continue
        # 해를 넘기는 일정(12월 문서의 1월 날짜)일 수 있으니 앞뒤 해도 본다.
        other = [y for y in (year + 1, year - 1) if weekday_of(y, month, day) == written]
        if other:
            problems.append(f'{shown} → {year}년이면 {actual}요일, {other[0]}년이면 맞음 — 연도 확인')
        elif actual is None:
            problems.append(f'{shown} → 달력에 없는 날짜')
        else:
            problems.append(f'{shown} → {year}년 기준 {actual}요일')
    return checked, problems, assumed


def compare(original, revised):
    # ponytail: difflib 는 수만 자를 넘으면 느려진다. 그때는 문단 단위로 나눠 잰다.
    a, b = squash(original), squash(revised)
    ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if (a or b) else 1.0
    nums = lambda t: Counter(n.replace(',', '') for n in NUMBER.findall(t))
    before, after = nums(original), nums(revised)
    return {
        'change_rate': 1 - ratio,
        'lost': sorted((before - after).elements()),
        'added': sorted((after - before).elements()),
    }


def report(text, original=None, max_sentence=120, year=None):
    m = measure(text, max_sentence)
    out = [
        f"글자 수: 공백 포함 {m['chars']:,}자 / 공백 제외 {m['chars_no_space']:,}자",
        f"예상 낭독 시간: {mmss(m['read_fast'])} ~ {mmss(m['read_slow'])} (1분 300자 ~ 250자 기준)",
        f"문장: {m['sentences']}개, 가장 긴 문장 {m['longest']}자",
    ]
    if m['long']:
        out.append(f"{max_sentence}자를 넘는 문장 {len(m['long'])}개:")
        out += [f"  - {len(s)}자: {s[:40]}…" for s in m['long'][:5]]
    if m['placeholders']:
        out.append(f"남은 빈칸 표시 {sum(m['placeholders'].values())}곳:")
        out += [f"  - {k}" + (f" ×{v}" if v > 1 else '') for k, v in m['placeholders'].items()]
    else:
        out.append('남은 빈칸 표시: 없음')
    checked, problems, assumed = check_weekdays(text, year)
    if problems:
        out.append(f'요일을 다시 볼 날짜 {len(problems)}곳 (요일이 적힌 날짜 {checked}곳 중):')
        out += [f'  - {p}' for p in problems]
    elif checked:
        out.append(f'요일 검산: 요일이 적힌 날짜 {checked}곳 모두 달력과 맞음')
    if assumed:
        out.append('  (연도가 적히지 않은 날짜는 ' + '·'.join(f'{y}년' for y in sorted(assumed)) + '으로 보고 검산함)')
    if original is not None:
        c = compare(original, text)
        warn = '  ← 30%를 넘었다. 과하게 고쳤는지 확인' if c['change_rate'] > 0.30 else ''
        out.append(f"변경률: {c['change_rate'] * 100:.1f}%{warn}")
        out.append('사라진 숫자: ' + (', '.join(c['lost']) if c['lost'] else '없음'))
        out.append('새로 생긴 숫자: ' + (', '.join(c['added']) if c['added'] else '없음'))
    return '\n'.join(out)


def selftest():
    draft = ('안녕하십니까.\n[삽입: 직위·성명]입니다.\n\n'
             '제도는 2026. 11. 19.(목)부터 시행합니다. 대상은 1,200명입니다.\n'
             '[확인 필요: 시행일]')
    m = measure(draft)
    assert m['placeholders'] == Counter({'[삽입: 직위·성명]': 1, '[확인 필요: 시행일]': 1}), m['placeholders']
    assert m['sentences'] == 4, sentences(PLACEHOLDER.sub('', draft))  # 날짜의 마침표에서 끊기지 않는다
    assert m['chars_no_space'] == len(squash(PLACEHOLDER.sub('', draft)))
    assert measure('가' * 300)['read_fast'] == 60 and measure('가' * 250)['read_slow'] == 60
    assert len(measure('가' * 130 + '.')['long']) == 1 and not measure('짧다.')['long']
    assert len(sentences('□ 현황\n ○ 접수 30건\n ○ 처리 28건')) == 3  # 개조식은 줄마다 한 항목
    same = compare('예산 1,200만 원을 3월에 집행한다.', '예산 1200만 원은 3월에 집행한다.')
    assert same['lost'] == [] and same['added'] == [] and same['change_rate'] < 0.2, same
    broken = compare('대상은 1,200명이다.', '대상은 1,300명이다.')
    assert broken['lost'] == ['1200'] and broken['added'] == ['1300'], broken
    assert compare('가나다', '가나다')['change_rate'] == 0 and compare('가나다', '라마바')['change_rate'] == 1
    assert '30%를 넘었다' in report('전혀 다른 글이다.', original='원래 문장은 이것이었다.')
    # 요일 검산 — 2000년 1월 1일은 토요일이다.
    assert check_weekdays('2000. 1. 1.(토) 14:00, 2000년 1월 3일(월요일)') == (2, [], set())
    assert check_weekdays('2000. 1. 1.(일)')[1] == ['2000. 1. 1.(일) → 토요일']
    assert check_weekdays('2000년 행사는 1월 1일(토)에 연다.') == (1, [], set())      # 앞의 연도를 따른다
    assert check_weekdays('1월 1일(토)', default_year=2000) == (1, [], {2000})       # 연도 가정을 알린다
    n, probs, _ = check_weekdays('1999. 12. 30.(목)부터 1. 1.(토)까지')              # 해를 넘기는 일정
    assert n == 2 and len(probs) == 1 and '2000년이면 맞음' in probs[0], probs
    assert '달력에 없는 날짜' in check_weekdays('2001. 2. 30.(금)')[1][0]
    assert check_weekdays('제3조(목적) 및 1. 가. (일)반 사항')[0] == 0                # 날짜가 아닌 것은 건드리지 않는다
    print('selftest 통과')


def main():
    ap = argparse.ArgumentParser(description='공문서 초안의 분량·긴 문장·빈칸·요일·변경률을 잰다.')
    ap.add_argument('draft', nargs='?', help="잴 글 파일. '-' 이면 표준 입력")
    ap.add_argument('--compare', metavar='원문', help='수정 전 원문 파일 (변경률·숫자 보존 검사)')
    ap.add_argument('--max-sentence', type=int, default=120, help='이 글자 수를 넘는 문장을 알린다 (기본 120)')
    ap.add_argument('--year', type=int, help='연도가 적히지 않은 날짜의 기준 연도 (기본: 글 속 앞선 연도, 없으면 올해)')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    if not args.draft:
        ap.error('잴 글 파일을 주거나 --selftest 를 쓴다')
    read = lambda p: sys.stdin.read() if p == '-' else open(p, encoding='utf-8').read()
    original = read(args.compare) if args.compare else None
    print(report(read(args.draft), original, args.max_sentence, args.year))


if __name__ == '__main__':
    main()
