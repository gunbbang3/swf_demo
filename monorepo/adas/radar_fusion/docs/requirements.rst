전방 레이더 융합
================

``//adas/radar_fusion`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 융합 주기
   :id: SWRQ_RDF_001
   :status: approved
   :asil: D

   레이더 5개의 물체 목록을 40 ms 안에 하나로 융합한다.

.. swreq:: 융합 거리 범위 검사
   :id: SWRQ_RDF_002
   :status: approved
   :asil: D

   융합 거리가 0 m 이하이거나 250 m를 넘으면 고장으로 판정한다.

.. swreq:: 레이더 입력 끊김 처리
   :id: SWRQ_RDF_003
   :status: approved
   :asil: D

   레이더 입력이 40 ms 넘게 끊기면 해당 레이더를 융합에서 제외한다.

.. swreq:: 성능 저하 알림
   :id: SWRQ_RDF_004
   :status: approved
   :asil: D

   레이더 2개 이상이 고장이면 감속 기능에 사용 불가를 알린다.

.. swreq:: 속도 필터
   :id: SWRQ_RDF_005
   :status: approved
   :asil: D

   같은 물체의 상대 속도 오차를 0.5 m/s 이하로 유지한다.

.. swreq:: 보정값 검사
   :id: SWRQ_RDF_006
   :status: approved
   :asil: D

   레이더 장착 각도 보정값의 범위를 부팅할 때 검사한다.

.. swreq:: 융합 결과 내용
   :id: SWRQ_RDF_007
   :status: approved
   :asil: C

   융합 결과에 신뢰도와 생성 시각을 함께 내보낸다.

.. swreq:: 진단 코드 저장
   :id: SWRQ_RDF_008
   :status: approved
   :asil: B

   고장 이력을 진단 코드로 저장한다.

.. swreq:: CRC 오류 시 이전 값 유지
   :id: SWRQ_RDF_009
   :status: approved
   :asil: D

   융합 결과의 CRC가 다르면 이전 값을 100 ms까지만 유지한다.

.. swreq:: 터널 가중치
   :id: SWRQ_RDF_010
   :status: draft
   :asil: D

   터널에서 융합 가중치를 낮춘다.

구현
----

.. src-trace::
   :project: src
   :directory: adas/radar_fusion/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: adas/radar_fusion/test

누락 조치
---------

.. action:: 성능 저하 알림: 단위검증 누락
   :id: ACT_RDF_001
   :status: open
   :resolves: SWRQ_RDF_004
   :gap: missing_test
   :assignee: park.jh
   :due: 2026-12-23
   :ticket: SWD-10634

.. action:: CRC 오류 시 이전 값 유지: 구현 누락
   :id: ACT_RDF_002
   :status: open
   :resolves: SWRQ_RDF_009
   :gap: missing_impl
   :assignee: lee.sy
   :due: 2026-12-30
   :ticket: SWD-10634

   CRC 처리 방식을 정한 뒤 구현.

.. action:: 속도 필터: 재확인 필요
   :id: ACT_RDF_003
   :status: open
   :resolves: SWRQ_RDF_005
   :gap: suspect
   :assignee: park.jh
   :due: 2026-12-18
   :ticket: SWD-10634

   오차 기준 변경 영향 확인.
