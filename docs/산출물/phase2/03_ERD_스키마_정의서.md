# ERD 스키마 정의서

| 항목 | 내용 |
|---|---|
| 버전 | v1.0 |
| 작성일 | 2026-12-25 |
| 작성자 | Claude (오케스트레이터) |
| 선행 산출물 | docs/산출물/phase2/01_아키텍처_정의서.md |

---

## 1. 엔티티 관계 다이어그램

```
ERD (핵심 엔티티)

┌──────────────┐       ┌──────────────────┐       ┌────────────────┐
│   Config     │       │  PipelineRun     │       │  Snapshot      │
│─────────────│       │─────────────────│       │───────────────│
│ id (PK)      │       │ id (PK)          │       │ id (PK)        │
│ key          │  1:N  │ snapshot_id (FK) │  N:1  │ created_at     │
│ value        │◄──────│ status           │──────►│ image_count    │
│ updated_at   │       │ started_at       │       │ class_count    │
└──────────────┘       │ ended_at         │       └────────────────┘
                       └──────────────────┘
                              │ 1:N
                              ▼
                       ┌──────────────────┐
                       │  PipelineStage   │
                       │─────────────────│
                       │ id (PK)          │
                       │ run_id (FK)      │
                       │ stage_name       │
                       │ status           │
                       │ started_at       │
                       │ ended_at         │
                       └──────────────────┘

┌──────────────────┐       ┌──────────────────┐
│  Release         │       │  BleedClass      │
│─────────────────│  1:N  │─────────────────│
│ id (PK)          │◄──────│ release_id (FK)  │
│ run_id (FK)      │       │ class_id         │
│ tflite_path      │       │ error_rate_sum   │
│ accuracy_before  │       │ reason           │
│ accuracy_after   │       └──────────────────┘
│ approved_at      │
└──────────────────┘

┌──────────────────┐       ┌──────────────────┐
│  IsolatedImage   │       │  User            │
│─────────────────│       │─────────────────│
│ id (PK)          │       │ id (PK)          │
│ original_path    │       │ username         │
│ reason           │       │ hashed_password  │
│ true_label       │       │ created_at       │
│ pred_label       │       └──────────────────┘
│ isolated_at      │
│ version_tag      │
└──────────────────┘
```

---

## 2. 엔티티별 필드 명세

### Config (런타임 설정)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | INTEGER | NO | PK, Auto | 설정 행 식별자 |
| key | VARCHAR(100) | NO | UNIQUE | 설정 키 (예: accuracy_threshold) |
| value | TEXT | NO | — | 설정값 (문자열로 저장, 타입은 key로 판단) |
| updated_at | DATETIME | NO | — | 마지막 변경 일시 |

**기본값**:
- `accuracy_threshold` → `"0.999"` (클래스별 학습 정확도 기준, 최솟값 70%)
- `min_images_per_class` → `"30"` (클래스별 최소 학습 이미지 수)
- `min_release_classes` → `"5"` (릴리스 가능 최소 클래스 수)

---

### Snapshot (학습 데이터 스냅샷)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | VARCHAR(36) | NO | PK | UUID v4 |
| created_at | DATETIME | NO | INDEX | 스냅샷 생성 일시 |
| image_count | INTEGER | NO | — | 스냅샷 내 총 이미지 수 |
| class_count | INTEGER | NO | — | 클래스 수 |
| dir_path | TEXT | NO | — | 스냅샷 디렉토리 경로 |

---

### PipelineRun (파이프라인 실행)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | VARCHAR(36) | NO | PK | UUID v4 |
| snapshot_id | VARCHAR(36) | YES | FK → Snapshot.id | 연결된 스냅샷 |
| status | VARCHAR(20) | NO | INDEX | pending / running / completed / failed |
| started_at | DATETIME | YES | — | 실행 시작 일시 |
| ended_at | DATETIME | YES | — | 실행 종료 일시 |

---

### PipelineStage (파이프라인 단계)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | INTEGER | NO | PK, Auto | 단계 행 식별자 |
| run_id | VARCHAR(36) | NO | FK → PipelineRun.id | 연결된 실행 |
| stage_name | VARCHAR(50) | NO | — | loading / cleaning / snapshot / training / converting / evaluating / releasing |
| status | VARCHAR(20) | NO | — | pending / running / completed / failed |
| started_at | DATETIME | YES | — | 단계 시작 일시 |
| ended_at | DATETIME | YES | — | 단계 종료 일시 |

---

### Release (릴리스)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | VARCHAR(36) | NO | PK | UUID v4 |
| run_id | VARCHAR(36) | NO | FK → PipelineRun.id | 생성된 파이프라인 실행 |
| tflite_path | TEXT | NO | — | 생성된 TFLite 파일 경로 |
| accuracy_before | FLOAT | NO | — | 변환 전 Keras 정확도 |
| accuracy_after | FLOAT | NO | — | 변환 후 TFLite 정확도 (Golden Set 기준) |
| included_classes | TEXT | NO | — | 릴리스에 포함된 클래스 ID 목록 (JSON 배열) |
| approved_at | DATETIME | NO | — | 릴리스 승인 일시 |

---

### BleedClass (블리-클래스 판정)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | INTEGER | NO | PK, Auto | 행 식별자 |
| release_id | VARCHAR(36) | NO | FK → Release.id | 연결된 릴리스 |
| class_id | VARCHAR(100) | NO | — | 블리-클래스로 판정된 클래스 ID |
| error_rate_sum | FLOAT | NO | — | 타 클래스 오탐 비율 합계 (≥0.10이면 블리-클래스) |
| reason | TEXT | YES | — | 판정 근거 (Confusion Matrix 기반) |

---

### IsolatedImage (격리 이미지)

| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|
| id | INTEGER | NO | PK, Auto | 행 식별자 |
| original_path | TEXT | NO | — | 원래 이미지 경로 |
| isolation_path | TEXT | NO | — | 격리 저장소 내 이미지 경로 |
| reason | VARCHAR(50) | NO | — | noise_label / bleed_class / manual |
| true_label | VARCHAR(100) | YES | — | 실제 라벨 (알려진 경우) |
| pred_label | VARCHAR(100) | YES | — | 모델 예측 라벨 |
| isolated_at | DATETIME | NO | — | 격리 일시 |
| version_tag | VARCHAR(50) | NO | — | Git 태그 또는 스냅샷 ID |

---

## 3. PK/FK 관계

| 테이블 | FK 필드 | 참조 테이블 | 참조 필드 | 삭제 정책 |
|---|---|---|---|---|
| PipelineRun | snapshot_id | Snapshot | id | SET NULL |
| PipelineStage | run_id | PipelineRun | id | CASCADE |
| Release | run_id | PipelineRun | id | RESTRICT |
| BleedClass | release_id | Release | id | CASCADE |
