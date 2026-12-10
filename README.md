# m_2_2 · Git 협업 미션 — 팀 유틸 함수 모음

GitHub Flow, Issue 연동 PR, 코드 리뷰, 충돌 해결을 직접 겪어 보는 팀 협업 연습 저장소입니다.
> **처음 합류한 팀원은 [TODO_TEAM.md](TODO_TEAM.md)부터 읽어 주세요.** 할 일, 역할 분담, 진행 현황을 정리해 두었습니다.

결과물은 **(A) 팀원별 유틸 함수 모음 (Python 3.10+)** 입니다. 복잡한 기능보다 협업 과정(브랜치 · PR · 리뷰 · 이슈 · 충돌 · 기록)이 핵심입니다.

## 팀원

| 이름 | GitHub | 담당 모듈 |
| --- | --- | --- |
| 전준호 | [@joonho0410](https://github.com/joonho0410) | `string_utils` |
| juhyulee | [@juhyulee](https://github.com/juhyulee) | `list_utils` |
| (팀원 C) | @TBD | TBD |

> 팀원 소개는 `team/` 폴더를 참고하세요.

## 폴더 구조

```
.
├── README.md
├── SUBMISSION.md              # 제출물 인덱스 (팀원별 Issue/PR/문서 링크)
├── TODO_TEAM.md               # 팀원 할 일 · 역할 분담 · 진행 현황
├── .github/                   # PR · Issue 템플릿
├── docs/
│   ├── CONTRIBUTING.md        # 협업 규칙 (브랜치/커밋/PR/리뷰/충돌)
│   ├── conflict-resolution.md # 충돌 해결 기록
│   ├── troubleshooting-log.md # amend/reset/revert/stash 기록
│   ├── git-history.md         # git log --graph 증빙
│   └── mission-guide.md       # 팀원용 진행 가이드 & 체크리스트
├── src/
│   ├── team_utils/            # 팀원별 유틸 함수 (결과물)
│   └── playground/            # 충돌 실습용 파일
├── tests/                     # unittest
└── team/                      # 팀원 소개
```

## 실행 / 테스트

```bash
# Python 3.10 이상
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## 유틸 함수 목록

| 함수 | 모듈 | 작성자 | 예시 |
| --- | --- | --- | --- |
| `unique_in_order` | `list_utils` | @juhyulee | `unique_in_order([3, 2, 3]) == [3, 2]` |
| `slugify(text)` | `string_utils` | 전준호 | `slugify("Hello, Git World!")` → `'hello-git-world'` |
| `truncate(text, max_length, suffix="...")` | `string_utils` | 전준호 | `truncate("Git collaboration", 10)` → `'Git col...'` |

## 문서

- [협업 가이드 (CONTRIBUTING)](docs/CONTRIBUTING.md)
- [충돌 해결 기록](docs/conflict-resolution.md)
- [트러블슈팅 기록](docs/troubleshooting-log.md)
- [Git 히스토리 증빙](docs/git-history.md)
- [미션 진행 가이드 (팀원용)](docs/mission-guide.md)
- [제출물 인덱스 (SUBMISSION)](SUBMISSION.md)
