미디어 · 블루투스
=================

``//ivi/media`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 기기 목록
   :id: SWRQ_MED_001
   :status: approved
   :asil: QM

   블루투스 기기를 5대까지 기억한다.

.. swreq:: 곡 정보 표시
   :id: SWRQ_MED_002
   :status: approved
   :asil: QM

   재생 중인 곡의 제목과 앨범을 표시한다.

.. swreq:: 음량 제어
   :id: SWRQ_MED_003
   :status: approved
   :asil: QM

   후진 기어를 넣으면 음량을 줄인다.

.. swreq:: 통화 전환
   :id: SWRQ_MED_004
   :status: approved
   :asil: QM

   통화가 오면 재생을 멈추고 끝나면 이어서 재생한다.

.. swreq:: 자동 재연결
   :id: SWRQ_MED_005
   :status: approved
   :asil: QM

   연결이 끊기면 10초 동안 다시 연결을 시도한다.

구현
----

.. src-trace::
   :project: src
   :directory: ivi/media/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: ivi/media/test

누락 조치
---------

.. action:: 곡 정보 표시: 단위검증 누락
   :id: ACT_MED_001
   :status: open
   :resolves: SWRQ_MED_002
   :gap: missing_test
   :due: 2026-12-26
   :ticket: SWD-10403
