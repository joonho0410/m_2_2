# Troubleshooting Log

> 아래 4개 시나리오를 팀 전체가 모두 수행한다. 각 팀원은 최소 1개 시나리오 기록에 참여하고, 참여자 이름/역할을 남긴다.

| 시나리오 | 명령 | 담당 | 상태 |
| --- | --- | --- | --- |
| amend | `git commit --amend` | TBD | 대기 |
| reset | `git reset --soft HEAD~1` | @juhyulee | 로컬 실습 완료 |
| revert | `git revert <commit>` | TBD | 대기 |
| stash | `git stash` / `git stash pop` | TBD | 대기 |

<!--
## 시나리오: <amend/reset/revert/stash>

### 참여자
- <name> (역할: 실행/기록/검토)

### 상황
- 문제가 무엇이었는지 (재현 가능한 설명)

### 시도한 명령/절차
```bash
git ...
```

### 결과
- 무엇이 어떻게 해결됐는지
- 주의할 점 (특히 원격 히스토리/협업 영향)

### 왜 이 방법을 선택했는가 (Why)
- 예: reset 대신 revert를 선택한 이유
-->

## reset --soft로 구현과 사용 문서 분리

**참여자** @juhyulee (실습 및 기록)

`feature/juhyulee-list-utils`에서 함수와 테스트, README 두 파일을 하나의 로컬 커밋(`fd9b259`)에 담았다. 구현과 사용 문서를 따로 검토할 수 있도록 push 전에 커밋을 나눴다.

1. `git reset --soft HEAD~1`을 실행했다. HEAD가 부모 커밋 `bb1ad19`로 이동했다. `git status --short`에는 아래처럼 다섯 파일 모두 첫 번째 열에 변경 표시가 남았다. 작업 내용이 그대로 스테이징되어 다시 작성할 필요가 없었다.

   ```text
   M  README.md
   M  src/team_utils/__init__.py
   A  src/team_utils/list_utils.py
   M  team/README.md
   A  tests/test_list_utils.py
   ```

2. `git restore --staged README.md team/README.md`로 문서만 스테이징에서 꺼냈다. 남은 구현과 테스트를 `650cde8`로 커밋한 뒤, `git add README.md team/README.md`로 문서를 다시 올려 `a3dd4e0`로 커밋했다.
3. `git diff --exit-code fd9b259 a3dd4e0`이 출력 없이 0으로 종료됐다. 두 커밋으로 나눈 뒤에도 최종 파일 내용은 처음과 같았다. `PYTHONPATH`를 `src`로 설정하고 `python -m unittest discover -s tests -v`를 실행해 테스트 5개 통과를 확인했다.

이 절차는 아직 공유하지 않은 개인 브랜치에서 수행한다. 이미 push한 커밋의 변경을 취소해야 한다면 팀원이 참조하는 히스토리를 유지하도록 `git revert`로 취소 커밋을 추가한다.
