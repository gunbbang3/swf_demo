Bazel 규칙 · 툴체인
===================

``//tools/bazel_rules`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 재현 빌드
   :id: SWRQ_BZL_001
   :status: approved
   :asil: TCL

   같은 입력으로 빌드하면 같은 바이너리를 만든다.

.. swreq:: 옵션 검사
   :id: SWRQ_BZL_002
   :status: approved
   :asil: TCL

   허용하지 않은 컴파일러 옵션이 있으면 빌드를 멈춘다.

.. swreq:: 태그 검사
   :id: SWRQ_BZL_003
   :status: approved
   :asil: TCL

   ASIL 태그가 없는 타깃을 찾아 알린다.

.. swreq:: 캐시 장애 대체
   :id: SWRQ_BZL_004
   :status: approved
   :asil: TCL

   원격 캐시가 응답하지 않으면 로컬에서 빌드한다.

구현
----

.. src-trace::
   :project: src
   :directory: tools/bazel_rules/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: tools/bazel_rules/test
