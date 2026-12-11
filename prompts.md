AI 활용 기록
- 학번 · 이름: 2026101018 백지훈
- 고른 데이터: 공부시간
- 쓴 AI 도구: ChatGPT
실제 대화에서 보낸 실행 결과와 요청을 기록했다. 공개 저장소의 개인정보 보호를 위해 로컬 사용자 폴더 이름만 [가림]으로 대체했다. 별도 질문 없이 실행 결과를 전달한 경우에도 해당 메시지를 기록했다.

내 기록
1. fix ① — 공통 버그
- 커밋 구간: fix ①
- 무엇이 막혀서: 원본 실행에서 102행 중 96행만 분석되었다.
보낸 프롬프트
S C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python main.py
=== 공부시간 분석 ===
읽은 행 수: 102
분석할 행 수: 96
버린 행 수: 6  (수치가 비어 있음 4 · 숫자가 아님 0 · 범위 밖 2)

[분류별 합계]
  영어                3,044 분
  수학                2,899 분
  프로그래밍             2,068 분
  English           1,189 분
  수학                  951 분
  물리                  913 분
  물 리                 620 분
  프로그래밍               525 분
  영 어                 323 분
  Programming         190 분
  Math                169 분

[분류별 건수]
  수학                   24 건
  영어                   19 건
  프로그래밍                14 건
  English               8 건
  물리                    8 건
  수학                    6 건
  물 리                   6 건
  프로그래밍                 5 건
  영 어                   3 건
  Programming           2 건
  Math                  1 건

[분류별 최댓값]
  English             239 분
  영어                  238 분
  프로그래밍               238 분
  수학                  231 분
  수학                  226 분
  물 리                 219 분
  물리                  217 분
  프로그래밍               194 분
  Math                169 분
  Programming         167 분
  영 어                 152 분

전체 평균: 134.3 분
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final>
- 받은 답: 파일 읽기 예외 처리를 제거하고 최댓값 검사에서 >=를 >로 변경하라는 답.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: 제안된 두 부분을 적용했다.
- 왜 바꿨나: 파일 오류를 숨기지 않고 600분을 포함하기 위해서다.
- 확인한 방법: 분석 96→98행, 범위 밖 2→0행. 커밋 6532162.
2-1. fix ② — 과목명 통일
- 커밋 구간: fix ②
- 무엇이 막혀서: 같은 과목이 11개 분류로 나뉘었다.
보낸 프롬프트
체 평균: 134.3 분
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python main.py
=== 공부시간 분석 ===
읽은 행 수: 102
분석할 행 수: 98
버린 행 수: 4  (수치가 비어 있음 4 · 숫자가 아님 0 · 범위 밖 0)

[분류별 합계]
  영어                3,044 분
  수학                2,899 분
  프로그래밍             2,668 분
  물리                1,513 분
  English           1,189 분
  수학                  951 분
  물 리                 620 분
  프로그래밍               525 분
  영 어                 323 분
  Programming         190 분
  Math                169 분

[분류별 건수]
  수학                   24 건
  영어                   19 건
  프로그래밍                15 건
  물리                    9 건
  English               8 건
  수학                    6 건
  물 리                   6 건
  프로그래밍                 5 건
  영 어                   3 건
  Programming           2 건
  Math                  1 건

[분류별 최댓값]
  물리                  600 분
  프로그래밍               600 분
  English             239 분
  영어                  238 분
  수학                  231 분
  수학                  226 분
  물 리                 219 분
  프로그래밍               194 분
  Math                169 분
  Programming         167 분
  영 어                 152 분

전체 평균: 143.8 분
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> git add main.py config.py
>> git commit -m "fix: 파일 읽기 예외 제거 및 경계값 포함"
>> git push
warning: in the working copy of 'config.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'main.py', LF will be replaced by CRLF the next time Git touches it
[main 6532162] fix: 파일 읽기 예외 제거 및 경계값 포함
 2 files changed, 5 insertions(+), 8 deletions(-)
Enumerating objects: 7, done.
- 받은 답: 공백 제거 및 딕셔너리로 한영 과목명을 통일하는 코드.
- 그대로 썼나: 고쳐서 썼다
- 내가 바꾼 것: 부분 붙여넣기에서 들여쓰기 오류가 발생하여 이후 AI의 도움으로 수정했다.
- 왜 바꿨나: 동일 과목을 정확히 집계하기 위해서다.
- 확인한 방법: 최종 분류 11→4개.
2-2. fix ② — 들여쓰기 오류
- 커밋 구간: fix ②
- 무엇이 막혀서: 부분 수정 후 IndentationError가 발생했다.
보낸 프롬프트
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python main.py
  File "C:\Users\[가림]\OneDrive\Desktop\ai-programming-final\main.py", line 36
    원값 = 행[설정["수치열"]]
IndentationError: unexpected indent
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> 
fwd-i-search: _
- 받은 답: 반복문 내부 들여쓰기를 맞추라는 답.
- 그대로 썼나: 안 썼다(해결되지 않음)
- 내가 바꾼 것: 안내에 따라 재시도했지만 오류가 계속되었다.
- 왜 바꿨나: 들여쓰기 구조를 바로잡기 위해서다.
- 확인한 방법: 재실행에서 같은 오류를 확인했다.
2-3. fix ② — 오류 재확인
- 커밋 구간: fix ②
- 무엇이 막혀서: 동일 오류가 반복되었다.
보낸 프롬프트
S C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python main.py
  File "C:\Users\[가림]\OneDrive\Desktop\ai-programming-final\main.py", line 36
    원값 = 행[설정["수치열"]]
IndentationError: unexpected indent
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final>
- 받은 답: main.py 전체를 보내 달라는 답.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: 전체 코드를 전달했다.
- 왜 바꿨나: 오류 위치를 정확히 확인하기 위해서다.
- 확인한 방법: 다음 요청에서 전체 코드를 전달했다.
2-4. fix ② — 코드 확인
- 커밋 구간: fix ②
- 무엇이 막혀서: 전체 코드에서 들여쓰기 오류를 찾을 필요가 있었다.
보낸 프롬프트
# -*- coding: utf-8 -*-
"""기록 CSV 를 읽어 분류별로 묶어 보는 프로그램.

실행
    python3 main.py

주의
    이 코드는 어딘가 고장나 있습니다. 어디가 왜 고장났는지 찾는 것이
    13주차의 첫 번째 일입니다. 고치기 전에 「명세」부터 복원하세요.
"""
import csv

import config


def 읽기(경로):
    """CSV 파일을 읽어 사전 목록으로 돌려준다."""
    행들 = []
    with open(경로, encoding="utf-8") as f:
        for 행 in csv.DictReader(f):
            행들.append(행)
    return 행들


def 정제(행들, 설정):
    """쓸 수 없는 행을 걸러 내고 (날짜, 분류, 수치) 목록으로 바꾼다."""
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


def 분석하고_출력하기(남김, 설정):
    """분류별 합계 · 건수 · 최댓값과 전체 평균을 화면에 찍는다."""
    단위 = 설정["단위"]

    print()
    print("[분류별 합계]")
    합계 = {}
    for 날짜, 분류, 값 in 남김:
        if 분류 not in 합계:
            합계[분류] = 0
        합계[분류] = 합계[분류] + 값
    for 분류 in sorted(합계, key=lambda k: -합계[k]):
        print("  %-12s %10s %s" % (분류, format(합계[분류], ","), 단위))

    print()
    print("[분류별 건수]")
    건수 = {}
    for 날짜, 분류, 값 in 남김:
        if 분류 not in 건수:
            건수[분류] = 0
        건수[분류] = 건수[분류] + 1
    for 분류 in sorted(건수, key=lambda k: -건수[k]):
        print("  %-12s %10s 건" % (분류, format(건수[분류], ",")))

    print()
    print("[분류별 최댓값]")
    최대 = {}
    for 날짜, 분류, 값 in 남김:
        if 분류 not in 최대:
            최대[분류] = 값
        if 값 > 최대[분류]:
            최대[분류] = 값
    for 분류 in sorted(최대, key=lambda k: -최대[k]):
        print("  %-12s %10s %s" % (분류, format(최대[분류], ","), 단위))

    print()
    if len(남김) > 0:
        전체합 = 0
        for 날짜, 분류, 값 in 남김:
            전체합 = 전체합 + 값
        print("전체 평균: %.1f %s" % (전체합 / len(남김), 단위))
    else:
        print("전체 평균: 분석할 행이 없습니다")


def main():
    설정 = config.설정()
    print("=== %s 분석 ===" % 설정["이름"])

    행들 = 읽기(설정["파일"])
    print("읽은 행 수: %d" % len(행들))

    남김, 버림 = 정제(행들, 설정)
    print("분석할 행 수: %d" % len(남김))
    print("버린 행 수: %d  (%s)" % (
        sum(버림.values()),
        " · ".join("%s %d" % (k, v) for k, v in 버림.items())))

    분석하고_출력하기(남김, 설정)


if __name__ == "__main__":
    main()
- 받은 답: 분류 대입 줄의 과도한 공백을 발견하고 정제 함수 전체 교체를 제안했다.
- 그대로 썼나: 안 썼다(전체 파일 교체를 다시 요청)
- 내가 바꾼 것: 부분 교체 대신 전체 파일을 요청했다.
- 왜 바꿨나: 수정 위치를 찾는 실수를 줄이기 위해서다.
- 확인한 방법: 다음 요청으로 전체 파일을 받았다.
2-5. fix ② — 전체 코드 요청
- 커밋 구간: fix ②
- 무엇이 막혀서: 부분 수정이 불편했다.
보낸 프롬프트
찾기 그 귀찮은데 이런일 생기면 그냥 통쨰로 지웠다 붙여넣게 써줘
- 받은 답: main.py 전체 교체 방식.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: 전체 코드를 교체했다.
- 왜 바꿨나: 들여쓰기와 위치 실수를 줄이기 위해서다.
- 확인한 방법: 98행 분석, 4개 분류, 평균 143.8분. 커밋 b564c35.
3. test — 테스트 붙이기
- 커밋 구간: test
- 무엇이 막혀서: 수정한 기능의 자동 검증이 필요했다.
보낸 프롬프트
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python main.py
=== 공부시간 분석 ===
읽은 행 수: 102
분석할 행 수: 98
버린 행 수: 4  (수치가 비어 있음 4 · 숫자가 아님 0 · 범위 밖 0)

[분류별 합계]
  영어                4,556 분
  수학                4,019 분
  프로그래밍             3,383 분
  물리                2,133 분

[분류별 건수]
  수학                   31 건
  영어                   30 건
  프로그래밍                22 건
  물리                   15 건

[분류별 최댓값]
  물리                  600 분
  프로그래밍               600 분
  영어                  239 분
  수학                  231 분

전체 평균: 143.8 분
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> git add main.py
>> git commit -m "fix: 공부시간 과목명 공백 제거 및 한영 표기 통일"
>> git push
warning: in the working copy of 'main.py', LF will be replaced by CRLF the next time Git touches it
[main b564c35] fix: 공부시간 과목명 공백 제거 및 한영 표기 통일
 1 file changed, 5 insertions(+)
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 16 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 542 bytes | 271.00 KiB/s, done.
Total 3 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 2 local objects.
To https://github.com/ttihun2/ai-programming-final.git
   6532162..b564c35  main -> main
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final>
- 받은 답: 정상값, 잘못된 값, 경계값, 과목명 통일, 없는 파일 테스트 5개.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: test_project.py에 적용했다.
- 왜 바꿨나: 수정 이후에도 정상 동작하는지 검증하기 위해서다.
- 확인한 방법: 5 passed. 커밋 4a3fced.
4-1. refactor — 구조 정리
- 커밋 구간: refactor
- 무엇이 막혀서: 분석과 출력이 섞여 있고 반복문이 중복되었다.
보낸 프롬프트
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> python -m pip install pytest
>> python -m pytest -v
Requirement already satisfied: pytest in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (9.2.0)
Requirement already satisfied: colorama>=0.4 in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (from pytest) (0.4.6)
Requirement already satisfied: iniconfig>=2 in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (from pytest) (2.3.1)
Requirement already satisfied: packaging>=24 in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (from pytest) (26.3)
Requirement already satisfied: pluggy<2,>=1.6 in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (from pytest) (1.7.0)
Requirement already satisfied: pygments>=2.15 in C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages (from pytest) (2.21.0)

[notice] A new release of pip is available: 26.2.1 -> 26.3.1
[notice] To update, run: C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\python.exe -m pip install --upgrade pip
============================= test session starts ==============================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Users\[가림]\AppData\Local\Python\pythoncore-3.14-64\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\[가림]\OneDrive\Desktop\ai-programming-final
plugins: cov-7.1.0
collected 5 items                                                               

test_project.py::test_정상값 PASSED                                       [ 20%]
test_project.py::test_잘못된값 PASSED                                     [ 40%]
test_project.py::test_경계값 PASSED                                       [ 60%]
test_project.py::test_과목명통일 PASSED                                   [ 80%]
test_project.py::test_없는파일 PASSED                                     [100%]

============================== 5 passed in 0.19s ===============================
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final> git add test_project.py
>> git commit -m "test: 정상값 예외값 경계값 과목명 통일 및 파일 오류 검증"
>> git push
[main 4a3fced] test: 정상값 예외값 경계값 과목명 통일 및 파일 오류 검증
 1 file changed, 63 insertions(+)
 create mode 100644 test_project.py
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 16 threads
Compressing objects: 100% (3/3), done.
Writing objects: 100% (3/3), 914 bytes | 182.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
To https://github.com/ttihun2/ai-programming-final.git
   b564c35..4a3fced  main -> main
PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final>
- 받은 답: 분석과 출력 함수 분리 및 반복문 통합.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: main.py 전체 코드를 교체했다.
- 왜 바꿨나: 가독성과 유지보수성을 높이기 위해서다.
- 확인한 방법: 기존 결과 유지, 5 passed. 커밋 1b410eb.
4-2. refactor — 비교 오류 해결
- 커밋 구간: refactor
- 무엇이 막혀서: 이전 코드 추출 시 한글 인코딩 오류가 발생했다.
보낸 프롬프트
>> python main.py > after.txt
>> fc.exe before.txt after.txt
  File "C:\Users\[가림]\OneDrive\Desktop\ai-programming-final\before_refactor.py", line 27
    ?④? = []
     ^
SyntaxError: invalid character '④' (U+2463)
파일을 비교합니다: before.txt - AFTER.TXT
다시 동기화하지 못했습니다. 파일에 너무 차이가 많습니다.
***** before.txt
***** AFTER.TXT
=
=
=
 
艸쌤??
꽲?
=
=
=



}??
됔 
?
 
1
0
2



꽲??
됔 
?
 
9
8



꽱갯 
됔 
?
 
4
 
 
(
헫
?
D쓴?
댤L?
4
 

 
+혨
?
D텍?
0
 

 
뵾?
?
0
)






[
꽲X뮬?
i臘?



 
 
틈?
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
4
,
5
5
6
 
꽲


 
 
헭?
*****

PS C:\Users\[가림]\OneDrive\Desktop\ai-programming-final>
- 받은 답: cmd와 UTF-8을 이용하고 fc.exe /b로 비교하라는 답.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: 기존 비교 명령어를 새 명령어로 교체했다. 프로그램은 수정하지 않았다.
- 왜 바꿨나: 한글 인코딩 오류를 해결하기 위해서다.
- 확인한 방법: FC: 다른 점이 없습니다. 리팩터링 전후 출력이 바이트 단위로 동일했다.
5. feat — 기능 더하기
- 고른 선택지: ③ 찾기 기능
- 커밋 구간: feat
- 무엇이 막혀서: 특정 과목의 개별 기록을 검색할 수 없었다.
보낸 프롬프트
공부시간 분석 프로그램에 ③ 찾기 기능을 추가해 줘.

- 과목명을 입력하면 해당 과목의 공부 기록을 검색할 수 있게 해 줘.
- 검색 결과의 건수와 합계도 출력해 줘.
- 검색 결과가 없는 경우도 처리해 줘.
- 기존 분석 기능과 테스트는 유지해 줘.
- 검색 기능을 검증하는 테스트도 추가해 줘.
- 수정할 파일은 전체 코드를 제공해 줘.
- 받은 답: --search 검색 기능 및 테스트 3개를 추가한 전체 코드.
- 그대로 썼나: 그대로 썼다
- 내가 바꾼 것: main.py와 test_project.py를 교체했다.
- 왜 바꿨나: 과목별 기록과 건수 및 합계를 확인하기 위해서다.
- 확인한 방법: 영어 30건 4,556분, 국어 0건 0분, 8 passed. 커밋 7b02be5.
마지막 — 전체를 돌아보며
- AI 에게 시킨 횟수: 위에 기록한 개발 관련 요청 10회 기준 (전체 대화 횟수는 아님).
- 그대로 쓴 것 / 고쳐 쓴 것: 위 기록 기준 7회 / 1회, 적용하지 않았거나 해결되지 않은 답변 2회. 직접 코드를 새로 작성한 것이 아니라 AI의 도움으로 수정했다.
- AI 가 가장 잘한 것: 버그 수정과 테스트 코드를 제공하고 실행 결과를 검증하도록 안내한 것이다.
- AI 가 가장 못한 것: PowerShell의 한글 인코딩 문제를 처음부터 고려하지 못했다. AI의 답변도 직접 실행하여 검증해야 한다는 점을 알게 되었다.