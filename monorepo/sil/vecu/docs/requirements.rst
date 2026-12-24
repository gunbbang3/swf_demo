vECU SIL 환경
=============

``//sil/vecu`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 태스크 주기
   :id: SWRQ_VEC_001
   :status: approved
   :asil: QM

   실제 ECU와 같은 주기로 태스크를 실행한다.

.. swreq:: 기록 재생
   :id: SWRQ_VEC_002
   :status: approved
   :asil: QM

   CAN 기록 파일을 시간에 맞춰 재생한다.

.. swreq:: 결과 재현
   :id: SWRQ_VEC_003
   :status: approved
   :asil: QM

   같은 입력이면 항상 같은 결과를 낸다.

.. swreq:: 고장 주입
   :id: SWRQ_VEC_004
   :status: approved
   :asil: QM

   고장을 주입하는 명령을 제공한다.

구현
----

.. src-trace::
   :project: src
   :directory: sil/vecu/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: sil/vecu/test

누락 조치
---------

.. action:: 결과 재현: 단위검증 누락
   :id: ACT_VEC_001
   :status: open
   :resolves: SWRQ_VEC_003
   :gap: missing_test
   :assignee: lim.th
   :due: 2027-01-08
   :ticket: SWD-11043
