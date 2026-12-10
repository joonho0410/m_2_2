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
