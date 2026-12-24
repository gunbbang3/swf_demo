Buildkite 파이프라인
====================

``//tools/buildkite`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 타깃 선택
   :id: SWRQ_BKT_001
   :status: approved
   :asil: TCL

   바뀐 파일에 영향을 받는 타깃만 테스트한다.

.. swreq:: 전체 실행
   :id: SWRQ_BKT_002
   :status: approved
   :asil: TCL

   타깃을 찾지 못하면 전체를 테스트한다.

.. swreq:: 로그 보관
   :id: SWRQ_BKT_003
   :status: approved
   :asil: TCL

   실패한 단계의 로그를 90일 동안 보관한다.

구현
----

.. src-trace::
   :project: src
   :directory: tools/buildkite/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: tools/buildkite/test

누락 조치
---------

.. action:: 로그 보관: 단위검증 누락
   :id: ACT_BKT_001
   :status: waived
   :resolves: SWRQ_BKT_003
   :gap: missing_test
   :assignee: bae.ys

   Buildkite 보관 설정으로 확인.
