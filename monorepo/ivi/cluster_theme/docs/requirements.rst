클러스터 테마
=============

``//ivi/cluster_theme`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 테마 전환
   :id: SWRQ_CTH_001
   :status: approved
   :asil: QM

   운전 모드에 맞춰 계기판 테마를 바꾼다.

.. swreq:: 경고등 색
   :id: SWRQ_CTH_002
   :status: approved
   :asil: QM

   경고등 색은 테마와 관계없이 고정한다.

.. swreq:: 전환 중 속도 표시 유지
   :id: SWRQ_CTH_003
   :status: approved
   :asil: QM

   테마를 바꾸는 동안 속도 표시가 끊기지 않는다.

.. swreq:: 설정 유지
   :id: SWRQ_CTH_004
   :status: approved
   :asil: QM

   사용자가 고른 테마를 다시 시동해도 유지한다.

.. swreq:: 야간 밝기
   :id: SWRQ_CTH_005
   :status: draft
   :asil: QM

   야간에는 밝기를 자동으로 낮춘다.

구현
----

.. src-trace::
   :project: src
   :directory: ivi/cluster_theme/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: ivi/cluster_theme/test

누락 조치
---------

.. action:: 전환 중 속도 표시 유지: 단위검증 누락
   :id: ACT_CTH_001
   :status: waived
   :resolves: SWRQ_CTH_003
   :gap: missing_test
   :assignee: kim.dy

   화면 녹화로 통합시험에서 확인.
