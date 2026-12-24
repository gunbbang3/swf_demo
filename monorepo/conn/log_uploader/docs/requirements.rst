차량 로그 업로드
================

``//conn/log_uploader`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 업로드 주기
   :id: SWRQ_LOG_001
   :status: approved
   :asil: QM

   로그를 압축해 하루 한 번 업로드한다.

.. swreq:: 이어 보내기
   :id: SWRQ_LOG_002
   :status: approved
   :asil: QM

   업로드가 실패하면 다음 연결 때 이어서 보낸다.

.. swreq:: 개인정보 제거
   :id: SWRQ_LOG_003
   :status: approved
   :asil: QM

   로그에서 위치와 전화번호를 지운다.

.. swreq:: 공간 정리
   :id: SWRQ_LOG_004
   :status: approved
   :asil: QM

   저장 공간이 10% 미만이면 오래된 로그부터 지운다.

구현
----

.. src-trace::
   :project: src
   :directory: conn/log_uploader/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: conn/log_uploader/test
