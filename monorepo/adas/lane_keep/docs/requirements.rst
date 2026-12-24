차선 유지 보조
==============

``//adas/lane_keep`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 이탈 거리
   :id: SWRQ_LKA_001
   :status: approved
   :asil: D

   차로 중앙에서 벗어난 거리를 20 ms마다 계산한다.

.. swreq:: 토크 제한
   :id: SWRQ_LKA_002
   :status: approved
   :asil: D

   조향 보조 토크를 3 Nm 이하로 제한한다.

.. swreq:: 운전자 개입
   :id: SWRQ_LKA_003
   :status: approved
   :asil: D

   운전자가 조향하면 100 ms 안에 보조를 멈춘다.

.. swreq:: 신뢰도 저하
   :id: SWRQ_LKA_004
   :status: approved
   :asil: D

   차선 인식 신뢰도가 기준보다 낮으면 보조를 해제한다.

.. swreq:: 곡률 조건
   :id: SWRQ_LKA_005
   :status: approved
   :asil: D

   곡률 반경 250 m 미만에서는 보조를 시작하지 않는다.

.. swreq:: 토크 감시
   :id: SWRQ_LKA_006
   :status: approved
   :asil: D

   토크 명령과 측정값이 0.5 Nm 넘게 다르면 고장으로 판정한다.

.. swreq:: 상태 알림
   :id: SWRQ_LKA_007
   :status: approved
   :asil: B

   보조 상태가 바뀌면 계기판에 알린다.

.. swreq:: 입력 순번 검사
   :id: SWRQ_LKA_008
   :status: approved
   :asil: D

   센서 입력의 순번이 건너뛰면 해당 입력을 버린다.

구현
----

.. src-trace::
   :project: src
   :directory: adas/lane_keep/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: adas/lane_keep/test

누락 조치
---------

.. action:: 입력 순번 검사: 단위검증 누락
   :id: ACT_LKA_001
   :status: open
   :resolves: SWRQ_LKA_008
   :gap: missing_test
   :assignee: choi.mk
   :due: 2026-12-19
   :ticket: SWD-10606
