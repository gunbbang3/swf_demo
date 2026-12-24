도어 모듈
=========

``//body/door`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 자동 잠금
   :id: SWRQ_DOR_001
   :status: approved
   :asil: A

   주행 속도 5 km/h를 넘으면 문을 자동으로 잠근다.

.. swreq:: 충돌 시 해제
   :id: SWRQ_DOR_002
   :status: approved
   :asil: A

   충돌 신호를 받으면 200 ms 안에 모든 문의 잠금을 푼다.

.. swreq:: 어린이 잠금
   :id: SWRQ_DOR_003
   :status: approved
   :asil: A

   어린이 잠금이 켜지면 뒷문 안쪽 손잡이를 무시한다.

.. swreq:: 대기 전류
   :id: SWRQ_DOR_004
   :status: approved
   :asil: QM

   도어 모듈은 대기 상태에서 0.3 mA 이하를 쓴다.

.. swreq:: 모터 보호
   :id: SWRQ_DOR_005
   :status: approved
   :asil: A

   잠금 모터가 1초 넘게 돌면 전원을 끊는다.

.. swreq:: 상태 송신
   :id: SWRQ_DOR_006
   :status: approved
   :asil: QM

   문 열림 상태를 CAN으로 100 ms마다 보낸다.

구현
----

.. src-trace::
   :project: src
   :directory: body/door/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: body/door/test

누락 조치
---------

.. action:: 대기 전류: 단위검증 누락
   :id: ACT_DOR_001
   :status: open
   :resolves: SWRQ_DOR_004
   :gap: missing_test
   :assignee: jung.wj
   :due: 2026-12-28
   :ticket: SWD-10803

   전류 측정 환경 준비 중.
