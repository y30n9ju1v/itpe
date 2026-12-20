---
title: "블룸 필터 (Bloom Filter)"
date: 2026-09-07T22:56:39+09:00
tags: ["pecs", "자료처리", "자료구조론", "블룸필터", "확률적자료구조", "해시함수"]
draft: false
exam_pecs: ["140회"]
---

## 개요

블룸 필터(Bloom Filter)는 "원소가 집합에 속하지 않음" 또는 "속할 가능성이 있음"을 매우 적은 메모리로 빠르게 판별하는 확률적(Probabilistic) 자료구조다. 거짓 긍정(False Positive)은 발생할 수 있으나 거짓 부정(False Negative)은 절대 발생하지 않는 것이 핵심 특성이다.

## 핵심 내용

### 구조와 동작 원리

- **비트 배열(Bit Array)**: 크기 m의 비트 배열을 0으로 초기화
- **k개의 해시 함수**: 원소 삽입 시 k개의 서로 다른 해시 함수로 k개의 비트 위치를 1로 설정

**삽입(Insert)**
```
원소 x → h1(x), h2(x), ..., hk(x) 계산 → 해당 위치의 비트를 모두 1로 설정
```

**조회(Query)**
```
원소 y → h1(y), ..., hk(y) 위치 확인
→ 모든 위치가 1이면: "속할 수 있음(Maybe)"
→ 하나라도 0이면: "확실히 속하지 않음(Definitely Not)"
```

### 오탐(False Positive) 발생 원리

- 서로 다른 원소들의 해시 위치가 우연히 겹쳐 모든 비트가 1이 되면, 실제로 삽입하지 않은 원소도 "존재할 수 있음"으로 잘못 판별
- 오탐률은 비트 배열 크기(m), 해시 함수 개수(k), 삽입 원소 수(n)에 따라 결정 — 배열이 클수록, 원소가 적을수록 오탐률 감소
- **삭제 불가**: 비트를 0으로 되돌리면 다른 원소의 정보까지 손상되므로 기본 블룸 필터는 원소 삭제 미지원(Counting Bloom Filter로 보완 가능)

### 일반 해시 테이블과의 비교

| 구분 | 해시 테이블 | 블룸 필터 |
|------|-----------|-----------|
| 메모리 사용량 | 원소 자체 저장 | 비트만 저장(극히 적음) |
| 정확도 | 100% 정확 | False Positive 가능 |
| False Negative | 없음 | 없음(보장) |
| 삭제 | 가능 | 기본형은 불가 |

## 실무 적용 예시

LSM-Tree 기반 스토리지 엔진(RocksDB, Cassandra)에서 특정 키가 어느 SSTable 파일에 있는지 디스크를 직접 읽기 전에 블룸 필터로 먼저 확인하여, 존재하지 않는 SSTable에 대한 불필요한 디스크 I/O를 사전에 차단한다. 웹 브라우저의 악성 URL 차단(Google Safe Browsing)에도 활용된다.

## 출제 포인트

- 블룸 필터의 삽입·조회 동작 원리(k개 해시 함수, 비트 배열)
- False Positive는 가능하지만 False Negative는 없다는 핵심 특성
- LSM-Tree에서 불필요한 디스크 I/O를 줄이는 역할

## 연관 개념

- [LSM-Tree]({{< relref "/docs/past-exams/03_DataProcessing/03_DBMS_Distributed/lsm-tree" >}}) — 블룸 필터의 대표 활용 사례
- [해시함수와 Rainbow Table]({{< relref "/docs/past-exams/06_InfoSecurity/01_SecurityTech/hash-function-rainbow-table" >}}) — 블룸 필터의 기반 기술인 해시 함수

## 참고 기출

- 140회 2교시 2번 (PECS)
