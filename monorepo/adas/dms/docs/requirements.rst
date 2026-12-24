운전자 모니터링
===============

``//adas/dms`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 졸음 판정
   :id: SWRQ_DMS_001
   :status: approved
   :asil: B

   눈 감김 비율로 졸음 단계를 1초마다 판정한다.

.. swreq:: 시선 이탈
   :id: SWRQ_DMS_002
   :status: approved
   :asil: B

   시선이 2초 넘게 전방을 벗어나면 주의 경고를 요청한다.

.. swreq:: 카메라 가림
   :id: SWRQ_DMS_003
   :status: approved
   :asil: B

   카메라가 가려지면 5초 안에 기능 제한을 알린다.

.. swreq:: 머리 방향 판정
   :id: SWRQ_DMS_004
   :status: approved
   :asil: B

   선글라스 착용 시 시선 대신 머리 방향으로 판정한다.

.. swreq:: 영상 외부 전송 금지
   :id: SWRQ_DMS_005
   :status: approved
   :asil: QM

   운전자 영상은 차량 밖으로 보내지 않는다.

.. swreq:: 이벤트 보관
   :id: SWRQ_DMS_006
   :status: approved
   :asil: QM

   경고 단계와 근거 값을 30초 동안 보관한다.

구현
----

.. src-trace::
   :project: src
   :directory: adas/dms/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: adas/dms/test

누락 조치
---------

.. action:: 머리 방향 판정: 단위검증 누락
   :id: ACT_DMS_001
   :status: open
   :resolves: SWRQ_DMS_004
   :gap: missing_test
   :assignee: lee.sy
   :due: 2026-12-29
   :ticket: SWD-10674

.. action:: 졸음 판정: 재확인 필요
   :id: ACT_DMS_002
   :status: open
   :resolves: SWRQ_DMS_001
   :gap: suspect
   :assignee: han.yj
   :due: 2026-12-24
   :ticket: SWD-10674

   졸음 임계값 변경.

.. action:: 영상 외부 전송 금지: 단위검증 누락
   :id: ACT_DMS_003
   :status: waived
   :resolves: SWRQ_DMS_005
   :gap: missing_test
   :assignee: han.yj

   네트워크 구성 검토로 확인.
