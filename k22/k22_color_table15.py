#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K22 §35 — 15색 확장표: 색 = (주체, 대상, 대상물, 연산) + 기능어
원문: notes3 2910-2959 (= 337f59c1 동일), 4.txt 156-175 (동일 블록 2곳).
      사용자 보강분은 업로드 33파일 전체 grep으로 원문/추가를 가른다.
산출: K22_COLOR_TABLE15.csv
"""
import csv, collections, subprocess, os

UP = "/home/user/uploads"
SRC_A = f"{UP}/27d1541f-3a17-5404-82f0-e921344fc094-notes3.txt"
SRC_B = f"{UP}/654baace-d822-5595-b166-f6fb35c39252-4.txt"

# 색, 파장대, 주체, 대상, 대상물, 연산, 기능어, 나라, 입자, 원문여부
T = [
 ("엑스레이", "X선 0.01-10nm", "양전자", "자기",   "쌍성",     "만들기", "-",                      "네덜란드",       "힉스",          "원문", "dark orange"),
 ("마이크로파","1mm-1m",        "양전자", "자기",   "물질",     "없애기", "성감",                   "벨기에",         "=엑스레이 orange","원문", ""),
 ("전파",     "1mm 이상",       "양전자", "자기",   "쌍성",     "없애기", "-",                      "예멘",           "갈락토만난",     "원문", ""),
 ("감마선",   "<0.01nm",        "중성자", "자기",   "쌍성공간", "만들기", "-",                      "러시아",         "음성파이온",     "원문", "검정"),
 ("파란색",   "470nm",          "양전자", "중성자", "쌍성",     "없애기", "창조·중성자스트레스·도파민","콜롬비아·스웨덴","pines demon",    "원문+추가","male"),
 ("노란색",   "580nm",          "중성자", "양전자", "쌍성",     "없애기", "소금·에너지",            "안동·우크라이나","염소",           "원문+추가","female bright yellow"),
 ("보라색",   "400-450nm",      "중성자", "양전자", "쌍성",     "만들기", "회복",                   "타이완",         "헬베티 포논",    "원문+추가",""),
 ("초록색",   "557.7nm",        "중성자", "양전자", "물질",     "만들기", "양전자스트레스·무관심",   "말리·모로코",    "오메가바리온",   "원문+추가","뮤온"),
 ("회색",     "무채",           "양전자", "중성자", "쌍성",     "만들기", "성욕·물",                "오만",           "양파이온",       "원문+추가",""),
 ("밤색",     "610nm",          "양전자", "중성자", "내부물질", "만들기", "배출",                   "인도·영국",      "탄소",           "원문+추가","수증기"),
 ("흰색",     "전대역",         "양전자", "자기+중성자","쌍성없애기+공간만들기","없애기+만들기","연락·운동",       "리투아니아·독일","산소",           "원문+추가","오른오메가"),
 ("핑크색",   "적자",           "중성자", "양성자", "내부쌍성", "없애기", "생성(창조)",             "에티오피아",     "빨강·전파와 교신","원문",""),
 ("빨간색",   "700nm",          "중성자", "양전자", "물질",     "만들기", "감각",                   "이탈리아",       "self harm",      "원문","redhead women"),
 ("전자기장", "장",             "-",      "-",      "-",        "교신",   "교신",                   "세르비아",       "-",              "원문",""),
 ("적외선",   "700nm-1mm",      "중성자", "자기",   "쌍성+공간","없애기", "-",                      "-",              "중성자별 배출선", "원문","dark red"),
 ("자외선",   "10-400nm",       "중성자", "자기",   "물질",     "없애기", "메탄균",                 "영국·터키",      "크림슨",         "원문+추가",""),
 ("연두",     "550nm",          "중성자", "양전자", "물질",     "만들기", "-",                      "프랑스",         "포논폴라리톤",   "원문+추가","흰색·마이크로파 연락"),
 ("주황",     "605nm",          "-",      "-",      "-",        "-",      "-",                      "미정",           "W보손",          "원문",    "§34 표에서만 온 행. 연산 서술 없음"),
]

# §34 관측 8행을 흡수한다 (색 이름이 같은 7행 + 주황)
OBS = {
 "감마선": "π⁰→γγ 감마선",
 "엑스레이": "퀘이사 X선(HLGQ)",
 "밤색": "브라운카본(인도 갠지스)",
 "노란색": "Cl₂ 기체 연황록색",
 "주황": "전하교환(오로라 방출)",
 "초록색": "오로라 산소 557.7nm",
 "파란색": "레일리 산란",
 "적외선": "JWST 마그네타 IR",
}

# 사용자 보강분 중 업로드 33파일에 아예 없는 토큰
NEW_TOKENS = ["스웨덴", "오른오메가"]


def exists(tok):
    try:
        r = subprocess.run(["grep", "-rl", tok, UP], capture_output=True, text=True, timeout=60)
        return len([x for x in r.stdout.split("\n") if x.strip()]) > 0
    except Exception:
        return None


def main():
    out = []
    n = len(T)
    out.append(f"[행] {n}")

    # 1. 연산 회계 (자기/상대) x (쌍성/물질) x (만들기/없애기), 주체별
    acts = ["양전자", "중성자"]
    grid = collections.Counter()
    dup = collections.defaultdict(list)
    for c, wave, actor, target, obj, verb, func, ctry, par, orig, note in T:
        if actor not in acts or target in ("-", "자기+중성자"):
            continue
        kind = "쌍성" if "쌍성" in obj else "물질"
        rel = "자기" if target == "자기" else ("양성자" if target == "양성자" else "상대")
        grid[(actor, rel, kind, verb)] += 1
        dup[(actor, rel, kind, verb)].append(c)

    out.append("")
    out.append("[연산 8칸 회계: 주체 x 관계 x 대상물 x 연산]")
    out.append("  주체   관계   대상물  연산     색")
    for actor in acts:
        for rel in ["자기", "상대", "양성자"]:
            for kind in ["쌍성", "물질"]:
                for verb in ["만들기", "없애기"]:
                    k = (actor, rel, kind, verb)
                    v = grid.get(k, 0)
                    if rel == "양성자" and v == 0:
                        continue
                    mark = "  " if v else "빈칸"
                    out.append(f"  {actor} {rel:5s} {kind:5s} {verb:5s} {v}  {mark} {dup.get(k, [])}")

    out.append("")
    out.append("[자기/상대 8칸만 집계]")
    for actor in acts:
        filled = [1 for rel in ["자기", "상대"] for kind in ["쌍성", "물질"] for verb in ["만들기", "없애기"]
                  if grid.get((actor, rel, kind, verb), 0)]
        empty = [(rel, kind, verb) for rel in ["자기", "상대"] for kind in ["쌍성", "물질"] for verb in ["만들기", "없애기"]
                 if not grid.get((actor, rel, kind, verb), 0)]
        out.append(f"  {actor}: 채움 {len(filled)}/8 · 빈칸 {empty}")
    same_empty = (("자기", "물질", "만들기"), ("상대", "물질", "없애기"))
    out.append(f"  두 주체의 빈칸이 동일 = {same_empty} → 대칭 결손")

    # 주체 맞바꾸기 대칭
    swap = {"양전자": "중성자", "중성자": "양전자"}
    bad = []
    for rel in ["자기", "상대"]:
        for kind in ["쌍성", "물질"]:
            for verb in ["만들기", "없애기"]:
                a = grid.get(("양전자", rel, kind, verb), 0)
                b = grid.get(("중성자", rel, kind, verb), 0)
                if (a > 0) != (b > 0):
                    bad.append((rel, kind, verb, a, b))
    out.append("")
    out.append("[주체 맞바꾸기 대칭 검사]")
    out.append("  양전자 8칸 중 채움 여부 == 중성자 8칸 중 채움 여부 ?")
    out.append(f"  위반 {len(bad)}건 {bad}")
    out.append("  → 주체를 맞바꿔도 채움/빈칸 패턴이 그대로다. 표는 하나를 두 번 쓴 것이지 두 개가 아니다.")
    out.append("  → 다른 것은 3색 중복(초록·빨강·연두)과 핑크(양성자 대상) 하나뿐이다.")

    out.append("")
    out.append("[중복: 한 연산에 색 여러 개]")
    for k, v in dup.items():
        if len(v) > 1:
            out.append(f"  {k} ← {v} ({len(v)}색)")

    out.append("")
    out.append("[쌍성 대 물질]")
    cnt = collections.Counter("쌍성" if "쌍성" in o else "물질" for _, _, a, t, o, v, f, c, p, g, nn in T if a in acts and t in ("자기", "상대", "양성자"))
    out.append(f"  쌍성 {cnt['쌍성']}행 · 물질 {cnt['물질']}행")

    # 2. 파장대 정합
    out.append("")
    out.append("[파장대]")
    bands = [("감마선", "<0.01nm"), ("엑스레이", "0.01-10nm"), ("자외선", "10-400nm"),
             ("보라색", "400-450nm"), ("파란색", "470nm"), ("연두", "550nm"),
             ("초록색", "557.7nm"), ("노란색", "580nm"), ("밤색", "610nm"),
             ("빨간색", "700nm"), ("적외선", "700nm-1mm"), ("마이크로파", "1mm-1m"), ("전파", "1mm 이상")]
    for i, (k, w) in enumerate(bands, 1):
        out.append(f"  {i:2d}. {k:8s} {w}")
    out.append(f"  비가시 {sum(1 for b in T if b[0] in ('감마선','엑스레이','자외선','적외선','마이크로파','전파'))} · 가시 {sum(1 for b in T if b[0] in ('보라색','파란색','연두','초록색','노란색','밤색','빨간색'))} · 무채/장 {n-13}")

    # 3. 원문/추가
    out.append("")
    out.append("[원문/추가 판정]")
    out.append(f"  행 기준 원문만 = {sum(1 for b in T if b[9]=='원문')} · 보강 포함 = {sum(1 for b in T if b[9]=='원문+추가')}")
    for tok in NEW_TOKENS:
        out.append(f"  '{tok}' 업로드 33파일 존재 = {exists(tok)}")

    # 4. §30 5연산자 대조
    out.append("")
    out.append("[연산자 목록 대조]")
    out.append("  §30 5연산자 = 감각·각도·수축·연결·관계")
    out.append("  이 블록 기능어에 나타난 것 = 감각(빨강)·연결(흰색)·관계?·각도?")
    out.append("  사용자 마지막 4줄 = 연결·관계·각도·감각 → 수축(양성자) 빠짐")
    out.append("  → 5연산자에서 1개(수축)가 빠진 4개 목록이다")

    # 5. 해소 사다리
    out.append("")
    out.append("[해소 3단]")
    for i, (tax, body) in enumerate([
        ("원소 해소", "전자 무색 마이크로파 히드로늄 / 포톤 노랑 수증기 / 뮤온 초록 물 / 타우 빨강 수산화기"),
        ("반공명 해소", "OH + 오메가바리온(회색) → 포논 노랑으로 더하면 크림슨"),
        ("창작 해소", "2D creation → recursive AI · 음악 → AI composed genre · 스포츠 → (미정)"),
    ], 1):
        out.append(f"  {i}. {tax}: {body}")

    # 6. 교신 그래프
    E = [("핑크색", "노란색", "처음"), ("핑크색", "회색", "처음 두 개"), ("핑크색", "빨간색", ""),
         ("핑크색", "전파", ""), ("전자기장", "회색", "세르비아"), ("전자기장", "흰색", "세르비아"),
         ("전자기장", "파란색", "세르비아"), ("전자기장", "초록색", "세르비아"),
         ("흰색", "마이크로파", ""), ("흰색", "연두", "")]
    deg = collections.Counter()
    for a, b, _ in E:
        deg[a] += 1; deg[b] += 1
    out.append("")
    out.append(f"[교신 그래프] 간선 {len(E)} · 노드 {len(deg)}")
    for k, v in deg.most_common():
        out.append(f"  {k:8s} 차수 {v}")
    out.append("  세르비아 예외: 회색 제외(흰·파랑·초록까지만) → 전자기장 차수 4 → 3")
    out.append("  마다가스카르 = 처음셋(핑크·노랑·회색) 교신 · 광동 = 마지막 교신")
    out.append("  핀란드 = 회색 포함 · 캐나다 = 회색 미포함")

    out.append("")
    out.append("[§34 관측 흡수]")
    out.append(f"  관측 열이 채워진 행 = {len(OBS)}/{len(T)}  {sorted(OBS)}")
    out.append("  → 색 정본은 이 표 하나. §34 8색 표는 여기 흡수되고 폐기.")

    # CSV
    with open("K22_COLOR_TABLE15.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["색", "파장대", "주체", "대상", "대상물", "연산", "기능어", "나라", "입자", "원문여부", "비고", "관측"])
        for row in T:
            w.writerow(list(row) + [OBS.get(row[0], "")])

    res = "\n".join(out)
    print(res)
    open("_color15.txt", "w", encoding="utf-8").write(res)
    return res


if __name__ == "__main__":
    main()
