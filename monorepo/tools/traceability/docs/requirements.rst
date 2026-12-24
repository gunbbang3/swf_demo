추적성 검사
===========

``//tools/traceability`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 태그 수집
   :id: SWRQ_TRC_001
   :status: approved
   :asil: TCL

   코드와 테스트의 요구사항 태그를 모두 수집한다.

.. swreq:: 링크 검사
   :id: SWRQ_TRC_002
   :status: approved
   :asil: TCL

   없는 요구사항을 가리키는 태그를 오류로 보고한다.

.. swreq:: 변경 알림
   :id: SWRQ_TRC_003
   :status: approved
   :asil: TCL

   요구사항이 바뀌면 연결된 코드와 테스트를 알린다.

.. swreq:: 리뷰 댓글
   :id: SWRQ_TRC_004
   :status: approved
   :asil: QM

   검사 결과를 리뷰에 댓글로 남긴다.

구현
----

.. src-trace::
   :project: src
   :directory: tools/traceability/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: tools/traceability/test

누락 조치
---------

.. action:: 변경 알림: 단위검증 누락
   :id: ACT_TRC_001
   :status: open
   :resolves: SWRQ_TRC_003
   :gap: missing_test
   :assignee: song.ej
   :due: 2026-12-29
   :ticket: SWD-10993
