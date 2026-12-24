SBOM 생성
=========

``//tools/sbom`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: SBOM 형식
   :id: SWRQ_SBM_001
   :status: approved
   :asil: QM

   릴리스마다 CycloneDX 형식의 SBOM을 만든다.

.. swreq:: 라이선스 표시
   :id: SWRQ_SBM_002
   :status: approved
   :asil: QM

   라이선스를 알 수 없는 구성요소를 표시한다.

.. swreq:: 출처 기록
   :id: SWRQ_SBM_003
   :status: approved
   :asil: QM

   구성요소의 출처 주소와 해시를 기록한다.

구현
----

.. src-trace::
   :project: src
   :directory: tools/sbom/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: tools/sbom/test
