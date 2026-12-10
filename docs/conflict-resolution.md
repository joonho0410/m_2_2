# Conflict Resolution Log

> 팀 전체 최소 2회, 그중 1회 이상은 **비자명 충돌**(같은 hunk 수정 / 이동·삭제 vs 내용 수정)이어야 한다.
> 실습 방법은 [mission-guide.md](mission-guide.md#3-충돌-실습)를 참고한다. 아래 템플릿을 복사해서 기록을 추가한다.

<!--
## 충돌 기록 #N — <한 줄 요약>

### 참여자
- 작성자(해결자): <name>
- 상대: <name>

### 상황 (What happened)
- 어떤 브랜치/파일에서, 어떤 명령을 실행할 때 충돌이 났는지
- 충돌 유형: content(같은 hunk) / modify-delete / rename

### 충돌 내용 (Conflict markers)
```txt
<<<<<<< HEAD
...
=======
...
>>>>>>> origin/main
```

### 해결 과정 (How)
- 선택한 해결 전략(keep both / choose one / refactor)과 이유
- 실제로 수행한 명령
```bash
git fetch origin
git merge origin/main
# 파일 수정 후
git add <file>
git commit
git push
```

### 결과 (Outcome)
- 최종 병합 결과 요약, 관련 PR/커밋 링크

### 배운 점 (Learnings)
- 다음에 예방하려면 무엇을 할지
-->

## 충돌 기록 #1 — 유틸 모듈 등록(`__init__.py`)과 README 함수 표 동시 수정

### 참여자
- 작성자(해결자): 전준호 (@joonho0410)
- 상대: @juhyulee

### 상황 (What happened)
- `feature/joonho0410-string-utils`(PR [#5](https://github.com/joonho0410/m_2_2/pull/5))가 리뷰를 기다리는 동안 @juhyulee의 `list_utils` PR [#11](https://github.com/joonho0410/m_2_2/pull/11)이 먼저 `main`에 병합됐다.
- 두 브랜치 모두 `bb1ad19`에서 갈라져 비어 있던 같은 자리를 채웠다. PR 브랜치에서 `git merge origin/main`을 실행하자 두 파일에서 충돌이 났다.
- 충돌 유형: content (같은 hunk 수정)
  - `src/team_utils/__init__.py`: 비어 있던 `__all__` 한 줄을 양쪽이 서로 다른 import와 목록으로 바꿈
  - `README.md`: 비어 있던 "유틸 함수 목록" 표의 같은 위치에 양쪽이 각자 행을 추가

### 충돌 내용 (Conflict markers)
```txt
# src/team_utils/__init__.py
<<<<<<< HEAD
from .string_utils import slugify, truncate

__all__: list[str] = ["slugify", "truncate"]
=======
from .list_utils import unique_in_order

__all__: list[str] = ["unique_in_order"]
>>>>>>> origin/main
```

```txt
# README.md (유틸 함수 목록 표)
<<<<<<< HEAD
| `slugify(text)` | `string_utils` | 전준호 | `slugify("Hello, Git World!")` → `'hello-git-world'` |
| `truncate(text, max_length, suffix="...")` | `string_utils` | 전준호 | `truncate("Git collaboration", 10)` → `'Git col...'` |
=======
| `unique_in_order` | `list_utils` | @juhyulee | `unique_in_order([3, 2, 3]) == [3, 2]` |
>>>>>>> origin/main
```

### 해결 과정 (How)
- 전략: **keep both + 합치기**. 어느 한쪽을 고르면 다른 팀원의 모듈이 패키지에서 import되지 않거나(`from team_utils import ...` 실패) 함수 목록에서 빠지므로, 둘 다 살렸다.
  - `__init__.py`: 두 import를 모듈 이름순으로 나란히 두고, `__all__`은 두 목록을 합쳐 `["slugify", "truncate", "unique_in_order"]`로 만들었다. 단순히 두 블록을 이어 붙이면 `__all__`이 두 번 대입돼 뒤의 값만 남으므로 한 줄로 합쳐야 했다.
  - `README.md`: 두 행을 모두 남기고 모듈 이름순(`list_utils` → `string_utils`)으로 정렬했다.
- 실제로 수행한 명령
```bash
git switch feature/joonho0410-string-utils
git fetch origin
git merge origin/main          # CONFLICT: README.md, src/team_utils/__init__.py
# 두 파일의 충돌 구간 정리
PYTHONPATH=src python3 -m unittest discover -s tests -v   # 14개 통과
git add README.md src/team_utils/__init__.py
git commit                     # 기본 머지 메시지
git push
```

### 결과 (Outcome)
- 해결 커밋: [`1998cf2`](https://github.com/joonho0410/m_2_2/commit/1998cf25bd410c78bdac65572f3d96ff8574ca04) (PR [#5](https://github.com/joonho0410/m_2_2/pull/5))
- `string_utils`와 `list_utils` 테스트 14개 모두 통과. rebase나 force push 없이 merge로 해결해서 기존 리뷰 코멘트와 커밋이 그대로 남았다.

### 배운 점 (Learnings)
- `__init__.py`의 `__all__`이나 README 표처럼 **모든 팀원이 같은 줄에 한 줄씩 추가하는 파일**은 충돌이 날 수밖에 없다. 리뷰가 길어질수록 `main`과의 거리도 벌어지므로, 다른 PR이 병합되면 바로 `git merge origin/main`으로 따라가는 편이 낫다.
- `__all__`처럼 값을 대입하는 줄은 "둘 다 남기기"를 기계적으로 하면 안 된다. 위아래로 붙이면 문법상 오류가 없어도 앞의 대입이 사라지므로, 의미 단위로 합친 뒤 테스트로 확인해야 한다.
