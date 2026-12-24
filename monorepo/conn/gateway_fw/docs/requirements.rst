CAN 게이트웨이
==============

``//conn/gateway_fw`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 허용 목록
   :id: SWRQ_GWF_001
   :status: approved
   :asil: C

   허용 목록에 없는 CAN ID는 전달하지 않는다.

.. swreq:: 빈도 제한
   :id: SWRQ_GWF_002
   :status: approved
   :asil: C

   메시지 빈도가 정한 한도를 넘으면 차단한다.

.. swreq:: 전달 지연
   :id: SWRQ_GWF_003
   :status: approved
   :asil: C

   도메인 사이 전달 지연을 2 ms 이하로 유지한다.

.. swreq:: 차단 기록
   :id: SWRQ_GWF_004
   :status: approved
   :asil: QM

   차단한 메시지의 ID와 횟수를 기록한다.

.. swreq:: 규칙 서명 검사
   :id: SWRQ_GWF_005
   :status: approved
   :asil: C

   필터 규칙의 서명이 맞지 않으면 이전 규칙을 쓴다.

.. swreq:: 세션 확인
   :id: SWRQ_GWF_006
   :status: approved
   :asil: C

   진단 세션에서만 규칙을 바꿀 수 있다.

.. swreq:: 버스 복구
   :id: SWRQ_GWF_007
   :status: approved
   :asil: C

   버스 오프가 되면 100 ms 뒤 복구를 시도한다.

.. swreq:: 규칙 변경 중 전달 유지
   :id: SWRQ_GWF_008
   :status: approved
   :asil: C

   규칙을 바꾸는 동안에도 안전 관련 메시지는 계속 전달한다.

구현
----

.. src-trace::
   :project: src
   :directory: conn/gateway_fw/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: conn/gateway_fw/test

누락 조치
---------

.. action:: 규칙 서명 검사: 단위검증 누락
   :id: ACT_GWF_001
   :status: open
   :resolves: SWRQ_GWF_005
   :gap: missing_test
   :assignee: oh.sb
   :due: 2026-12-17
   :ticket: SWD-10922

   테스트용 서명 키 필요.
