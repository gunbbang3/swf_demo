OTA 클라이언트
==============

``//conn/ota_client`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 서명 검증
   :id: SWRQ_OTA_001
   :status: approved
   :asil: B

   업데이트 패키지의 서명을 설치 전에 검증한다.

.. swreq:: 다운로드 재시도
   :id: SWRQ_OTA_002
   :status: approved
   :asil: B

   서명 검증에 실패하면 다운로드를 3회까지 다시 시도한다.

.. swreq:: 전원 차단 후 이어서 설치
   :id: SWRQ_OTA_003
   :status: approved
   :asil: B

   설치 중 전원이 끊기면 이어서 설치한다.

.. swreq:: 롤백
   :id: SWRQ_OTA_004
   :status: approved
   :asil: B

   설치에 실패하면 이전 버전으로 되돌린다.

.. swreq:: 설치 조건
   :id: SWRQ_OTA_005
   :status: approved
   :asil: B

   주차 상태가 아니면 설치를 시작하지 않는다.

.. swreq:: 전체 이미지 확인
   :id: SWRQ_OTA_006
   :status: approved
   :asil: B

   차등 패키지를 적용한 뒤 전체 이미지의 해시를 확인한다.

.. swreq:: 결과 보고
   :id: SWRQ_OTA_007
   :status: approved
   :asil: QM

   설치 결과와 버전을 서버에 보고한다.

구현
----

.. src-trace::
   :project: src
   :directory: conn/ota_client/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: conn/ota_client/test

누락 조치
---------

.. action:: 전체 이미지 확인: 단위검증 누락
   :id: ACT_OTA_001
   :status: open
   :resolves: SWRQ_OTA_006
   :gap: missing_test
   :assignee: kang.mj
   :due: 2026-12-24
   :ticket: SWD-10463
