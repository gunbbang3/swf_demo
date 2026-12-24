주차 보조
=========

``//adas/parking`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 거리 계산
   :id: SWRQ_PRK_001
   :status: approved
   :asil: B

   초음파 센서 12개로 장애물 거리를 50 ms마다 계산한다.

.. swreq:: 정지 요청
   :id: SWRQ_PRK_002
   :status: approved
   :asil: B

   장애물이 30 cm 안에 있으면 정지를 요청한다.

.. swreq:: 간섭 제거
   :id: SWRQ_PRK_003
   :status: approved
   :asil: B

   센서 간섭으로 튄 값을 3회 연속 확인한 뒤 반영한다.

.. swreq:: 센서 고장
   :id: SWRQ_PRK_004
   :status: approved
   :asil: B

   센서 고장이면 해당 구역을 사용 불가로 표시한다.

.. swreq:: 속도 조건
   :id: SWRQ_PRK_005
   :status: approved
   :asil: B

   주차 속도가 10 km/h를 넘으면 기능을 끈다.

.. swreq:: 경고음
   :id: SWRQ_PRK_006
   :status: approved
   :asil: QM

   접근 경고음 간격을 거리에 따라 바꾼다.

.. swreq:: 주차선 표시
   :id: SWRQ_PRK_007
   :status: obsolete
   :asil: B

   주차선 인식 결과를 화면에 겹쳐 표시한다.

구현
----

.. src-trace::
   :project: src
   :directory: adas/parking/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: adas/parking/test
