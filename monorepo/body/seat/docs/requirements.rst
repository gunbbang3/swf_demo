시트 메모리
===========

``//body/seat`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 프로필 저장
   :id: SWRQ_SEA_001
   :status: approved
   :asil: QM

   운전자마다 시트 위치를 3개까지 저장한다.

.. swreq:: 프로필 불러오기
   :id: SWRQ_SEA_002
   :status: approved
   :asil: QM

   저장한 위치를 불러올 때 5초 안에 이동을 마친다.

.. swreq:: 주행 중 이동 금지
   :id: SWRQ_SEA_003
   :status: approved
   :asil: QM

   주행 중에는 저장한 위치로 자동 이동하지 않는다.

.. swreq:: 운전자 구분
   :id: SWRQ_SEA_004
   :status: approved
   :asil: QM

   스마트키로 운전자를 구분해 프로필을 고른다.

.. swreq:: 과부하 정지
   :id: SWRQ_SEA_005
   :status: approved
   :asil: QM

   이동 중 전류가 기준을 넘으면 멈춘다.

구현
----

.. src-trace::
   :project: src
   :directory: body/seat/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: body/seat/test

누락 조치
---------

.. action:: 운전자 구분: 단위검증 누락
   :id: ACT_SEA_001
   :status: open
   :resolves: SWRQ_SEA_004
   :gap: missing_test
   :assignee: yoon.ar
   :due: 2027-01-15
   :ticket: SWD-10882

.. action:: 운전자 구분: 구현 누락
   :id: ACT_SEA_002
   :status: open
   :resolves: SWRQ_SEA_004
   :gap: missing_impl
   :assignee: yoon.ar
   :due: 2027-01-15
   :ticket: SWD-10882

   CR-1088에서 구현 예정.
