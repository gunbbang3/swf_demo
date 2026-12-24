# 추적성

요구사항이 코드와 단위테스트까지 이어지는지 확인하고, 빠진 곳을 찾아 관리합니다. 요구사항은 [sphinx-needs](https://sphinx-needs.readthedocs.io), 코드와 테스트의 표식은 [sphinx-codelinks](https://codelinks.useblocks.com)로 읽습니다. 지금 들어 있는 내용은 샘플입니다.

| 경로 | 내용 |
|---|---|
| `monorepo/<모듈>/docs/requirements.rst` | 모듈의 SW 요구사항(SWE.1)과 누락 조치 |
| `monorepo/<모듈>/src/`, `test/` | 코드와 단위테스트. 주석 표식으로 요구사항에 연결 |
| `monorepo/conf.py`, `ubproject.toml` | Sphinx, sphinx-needs, sphinx-codelinks 설정 |
| `scripts/collect_trace.py` | 빌드 결과(`needs.json`)에서 화면 데이터(`site/data/trace.json`) 생성. 표식 없는 함수도 찾음 |
| `traceability/history.csv` | 추이 그래프에 쓰는 주별 이력. 아직 자동으로 쌓이지 않음 |

## 요구사항

```rst
.. swreq:: 융합 거리 범위 검사
   :id: SWRQ_RDF_002
   :status: approved
   :asil: D

   융합 거리가 0 m 이하이거나 250 m를 넘으면 고장으로 판정한다.
```

`status`는 `draft`(검토 중), `approved`(승인), `obsolete`(폐기)입니다. 승인된 요구사항만 누락을 따집니다. ID는 바꾸지 않습니다.

## 코드와 단위테스트의 표식

함수 바로 위에 한 줄 주석으로 `제목, ID, 요구사항` 순서로 적습니다. 요구사항이 여러 개면 `;`로 나눕니다.

```c
// @impl 융합 거리 범위 검사, IMPL_RDF_002, SWRQ_RDF_002[fp.startswith('361886ef')]
int check_range(void) { ... }

// @test 경계값, TEST_RDF_002, SWRQ_RDF_002[fp.startswith('361886ef')]
void test_check_range(void) { ... }
```

`fp`는 sphinx-needs가 요구사항의 제목, 내용, ASIL로 계산하는 지문입니다. 요구사항이 바뀌면 지문이 달라져 연결된 코드와 테스트가 "재확인 필요"로 나옵니다. 내용을 확인한 뒤 새 지문의 앞 8자리로 고치면 없어집니다. 지금 지문은 화면에서 모듈을 펼치면 보입니다.

테스트의 제목은 `quality/`의 "실패한 테스트"와 맞춰 봅니다. 타깃(`//모듈:파일 이름`)과 제목이 같은 테스트가 실패했으면 화면에 "테스트 실패"로 표시합니다.

## 누락과 조치

| 누락 | 조건 | `:gap:` |
|---|---|---|
| 구현 누락 | 승인된 요구사항에 연결된 코드가 없음 | `missing_impl` |
| 단위검증 누락 | 승인된 요구사항에 연결된 단위테스트가 없음 | `missing_test` |
| 재확인 필요 | 표식의 지문이 지금 요구사항과 다르거나 없음 | `suspect` |
| 요구사항 없는 코드·테스트 | 함수에 표식이 없거나, 표식에 요구사항이 없음 | `no_requirement` |
| 끊어진 링크 | 없거나 폐기된 요구사항을 가리킴 | `broken_link` |

코드는 `static`이 아닌 함수를, 테스트는 이름이 `test`로 시작하는 함수를 확인합니다. 해결 계획은 요구사항 문서에 함께 적습니다.

```rst
.. action:: 성능 저하 알림: 단위검증 누락
   :id: ACT_RDF_001
   :status: open
   :resolves: SWRQ_RDF_004
   :gap: missing_test
   :assignee: park.jh
   :due: 2026-12-23
   :ticket: SWD-10634
```

다른 방법으로 검증했으면 `status`를 `waived`로 하고 본문에 사유를 적습니다. 예외는 적어 둔 `gap`에만 적용됩니다. 표식이 없는 함수는 ID가 없으므로 표식을 먼저 달아야 조치를 등록할 수 있습니다.

## 빌드

Python 3.13 이상이 필요합니다.

```
pip install -r monorepo/requirements-docs.txt
python3 scripts/collect_owners.py
sphinx-build -W --keep-going -b html monorepo site/docs
python3 scripts/collect_trace.py
```

`main`에 반영하면 GitHub Actions가 같은 순서로 빌드하고, 열려 있는 화면은 3분 안에 새 결과를 읽습니다. 문법 오류, 겹친 ID, 사유 없는 예외 승인은 빌드를 실패시킵니다. 누락 자체는 빌드를 막지 않습니다.
