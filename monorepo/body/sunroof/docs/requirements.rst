선루프
======

``//body/sunroof`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 끼임 감지
   :id: SWRQ_SRF_001
   :status: approved
   :asil: B

   닫히는 중 100 N이 넘는 힘을 감지하면 멈추고 다시 연다.

.. swreq:: 반전 이동
   :id: SWRQ_SRF_002
   :status: approved
   :asil: B

   다시 열 때 200 mm 이상 움직인다.

.. swreq:: 전원 조건
   :id: SWRQ_SRF_003
   :status: approved
   :asil: B

   시동을 끄면 10분 뒤 동작을 막는다.

.. swreq:: 우천 닫힘
   :id: SWRQ_SRF_004
   :status: approved
   :asil: QM

   비가 감지되면 자동으로 닫는다.

.. swreq:: 위치 센서 고장
   :id: SWRQ_SRF_005
   :status: approved
   :asil: B

   위치 센서가 고장이면 원터치 닫힘을 막는다.

구현
----

.. src-trace::
   :project: src
   :directory: body/sunroof/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: body/sunroof/test

누락 조치
---------

.. action:: 끼임 감지: 재확인 필요
   :id: ACT_SRF_001
   :status: open
   :resolves: SWRQ_SRF_001
   :gap: suspect
   :assignee: jung.wj
   :due: 2026-12-22
   :ticket: SWD-10853

   끼임 힘 기준 변경.
