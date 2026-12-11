# -*- coding: utf-8 -*-
"""공부시간 CSV를 읽어 과목별로 분석하고 검색하는 프로그램."""
import csv
import argparse

import config


def 읽기(경로):
    """CSV 파일을 읽어 사전 목록으로 돌려준다."""
    행들 = []
    with open(경로, encoding="utf-8") as f:
        for 행 in csv.DictReader(f):
            행들.append(행)
    return 행들


def 정제(행들, 설정):
    """쓸 수 없는 행을 걸러 내고 날짜, 분류, 수치 목록으로 바꾼다."""
    남김 = []
    버림 = {"수치가 비어 있음": 0, "숫자가 아님": 0, "범위 밖": 0}

    for 행 in 행들:
        분류 = 행[설정["분류열"]]
        if 설정["이름"] == "공부시간":
            분류 = 분류.replace(" ", "")
            과목명 = {"English": "영어", "Math": "수학", "Programming": "프로그래밍"}
            분류 = 과목명.get(분류, 분류)

        원값 = 행[설정["수치열"]]

        if 원값 is None or 원값.strip() == "":
            버림["수치가 비어 있음"] += 1
            continue

        try:
            값 = int(원값)
        except ValueError:
            버림["숫자가 아님"] += 1
            continue

        if 값 < 0 or 값 > 설정["최댓값"]:
            버림["범위 밖"] += 1
            continue

        남김.append((행[설정["날짜열"]], 분류, 값))

    return 남김, 버림


def 분석(남김):
    """분류별 합계, 건수, 최댓값과 전체 평균을 계산한다."""
    합계 = {}
    건수 = {}
    최대 = {}
    전체합 = 0

    for 날짜, 분류, 값 in 남김:
        if 분류 not in 합계:
            합계[분류] = 0
            건수[분류] = 0
            최대[분류] = 값

        합계[분류] += 값
        건수[분류] += 1

        if 값 > 최대[분류]:
            최대[분류] = 값

        전체합 += 값

    평균 = None
    if len(남김) > 0:
        평균 = 전체합 / len(남김)

    return 합계, 건수, 최대, 평균


def 출력(합계, 건수, 최대, 평균, 설정):
    """분석 결과를 화면에 출력한다."""
    단위 = 설정["단위"]

    print()
    print("[분류별 합계]")
    for 분류 in sorted(합계, key=lambda k: -합계[k]):
        print("  %-12s %10s %s" % (분류, format(합계[분류], ","), 단위))

    print()
    print("[분류별 건수]")
    for 분류 in sorted(건수, key=lambda k: -건수[k]):
        print("  %-12s %10s 건" % (분류, format(건수[분류], ",")))

    print()
    print("[분류별 최댓값]")
    for 분류 in sorted(최대, key=lambda k: -최대[k]):
        print("  %-12s %10s %s" % (분류, format(최대[분류], ","), 단위))

    print()
    if 평균 is not None:
        print("전체 평균: %.1f %s" % (평균, 단위))
    else:
        print("전체 평균: 분석할 행이 없습니다")


def 검색(남김, 검색어):
    """과목명으로 기록을 검색하고 결과를 반환한다."""
    검색어 = 검색어.replace(" ", "").casefold()
    과목명 = {
        "english": "영어",
        "math": "수학",
        "programming": "프로그래밍",
    }
    검색어 = 과목명.get(검색어, 검색어)

    if not 검색어:
        return []

    return [
        (날짜, 분류, 값)
        for 날짜, 분류, 값 in 남김
        if 검색어 in 분류.casefold()
    ]


def 검색_출력(결과, 검색어, 설정):
    """검색된 기록과 건수, 합계를 출력한다."""
    단위 = 설정["단위"]

    print()
    print("[과목 검색 결과: %s]" % 검색어)

    if not 결과:
        print("검색 결과가 없습니다.")
        print("검색 건수: 0건")
        print("검색 합계: 0 %s" % 단위)
        return

    for 날짜, 분류, 값 in 결과:
        print("  %s | %s | %s %s" % (날짜, 분류, 값, 단위))

    print("검색 건수: %d건" % len(결과))
    print("검색 합계: %s %s" % (
        format(sum(값 for 날짜, 분류, 값 in 결과), ","),
        단위))


def main():
    파서 = argparse.ArgumentParser(description="공부시간 분석 프로그램")
    파서.add_argument("--search", help="검색할 과목명")
    인자 = 파서.parse_args()

    설정 = config.설정()
    print("=== %s 분석 ===" % 설정["이름"])

    행들 = 읽기(설정["파일"])
    print("읽은 행 수: %d" % len(행들))

    남김, 버림 = 정제(행들, 설정)
    print("분석할 행 수: %d" % len(남김))
    print("버린 행 수: %d  (%s)" % (
        sum(버림.values()),
        " · ".join("%s %d" % (k, v) for k, v in 버림.items())))

    합계, 건수, 최대, 평균 = 분석(남김)
    출력(합계, 건수, 최대, 평균, 설정)

    if 인자.search is not None:
        결과 = 검색(남김, 인자.search)
        검색_출력(결과, 인자.search, 설정)


if __name__ == "__main__":
    main()
