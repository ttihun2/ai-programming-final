import pytest
import main
import config


설정 = config.설정()


def 행_만들기(분류, 수치):
    return {
        설정["날짜열"]: "2026-12-01",
        설정["분류열"]: 분류,
        설정["수치열"]: 수치,
    }


def test_정상값():
    남김, 버림 = main.정제([행_만들기("수학", "120")], 설정)
    assert 남김 == [("2026-12-01", "수학", 120)]
    assert sum(버림.values()) == 0


def test_잘못된값():
    행들 = [
        행_만들기("수학", ""),
        행_만들기("수학", "abc"),
        행_만들기("수학", "-1"),
        행_만들기("수학", "601"),
    ]
    남김, 버림 = main.정제(행들, 설정)
    assert 남김 == []
    assert 버림["수치가 비어 있음"] == 1
    assert 버림["숫자가 아님"] == 1
    assert 버림["범위 밖"] == 2


def test_경계값():
    행들 = [
        행_만들기("수학", "0"),
        행_만들기("수학", "600"),
    ]
    남김, 버림 = main.정제(행들, 설정)
    assert len(남김) == 2
    assert 남김[0][2] == 0
    assert 남김[1][2] == 600
    assert sum(버림.values()) == 0


def test_과목명통일():
    행들 = [
        행_만들기("영어", "60"),
        행_만들기("English", "30"),
        행_만들기("영 어", "90"),
    ]
    남김, 버림 = main.정제(행들, 설정)
    assert len(남김) == 3
    assert all(분류 == "영어" for 날짜, 분류, 값 in 남김)
    assert sum(버림.values()) == 0


def test_없는파일(tmp_path):
    with pytest.raises(FileNotFoundError):
        main.읽기(tmp_path / "없는파일.csv")
