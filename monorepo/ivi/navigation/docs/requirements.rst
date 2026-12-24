내비게이션
==========

``//ivi/navigation`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 재탐색
   :id: SWRQ_NAV_001
   :status: approved
   :asil: QM

   경로를 벗어나면 3초 안에 다시 탐색한다.

.. swreq:: 위치 추정
   :id: SWRQ_NAV_002
   :status: approved
   :asil: QM

   터널에서는 차속으로 위치를 추정한다.

.. swreq:: 지도 갱신
   :id: SWRQ_NAV_003
   :status: approved
   :asil: QM

   지도 데이터는 백그라운드에서 갱신한다.

.. swreq:: 평균 속도 대체
   :id: SWRQ_NAV_004
   :status: approved
   :asil: QM

   교통 정보가 없으면 저장된 평균 속도를 쓴다.

.. swreq:: 기록 삭제
   :id: SWRQ_NAV_005
   :status: approved
   :asil: QM

   목적지 기록은 사용자가 지울 수 있다.

구현
----

.. src-trace::
   :project: src
   :directory: ivi/navigation/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: ivi/navigation/test

누락 조치
---------

.. action:: 평균 속도 대체: 단위검증 누락
   :id: ACT_NAV_001
   :status: open
   :resolves: SWRQ_NAV_004
   :gap: missing_test
   :assignee: seo.hn
   :due: 2026-12-16
   :ticket: SWD-10212
