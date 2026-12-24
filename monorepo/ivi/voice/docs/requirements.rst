음성 비서
=========

``//ivi/voice`` 모듈의 SW 요구사항(SWE.1)입니다. 코드와 단위테스트는 소스의 표식에서 자동으로 가져옵니다.

SW 요구사항
-----------

.. swreq:: 호출어
   :id: SWRQ_VOI_001
   :status: approved
   :asil: QM

   호출어를 한국어, 영어, 독일어로 인식한다.

.. swreq:: 음성 차단
   :id: SWRQ_VOI_002
   :status: approved
   :asil: QM

   호출어를 듣기 전에는 음성을 저장하지 않는다.

.. swreq:: 오프라인 명령
   :id: SWRQ_VOI_003
   :status: approved
   :asil: QM

   네트워크가 없으면 차량 제어 명령만 처리한다.

.. swreq:: 응답 시간
   :id: SWRQ_VOI_004
   :status: approved
   :asil: QM

   인식 결과를 1.5초 안에 보여준다.

구현
----

.. src-trace::
   :project: src
   :directory: ivi/voice/src

단위테스트
----------

.. src-trace::
   :project: test
   :directory: ivi/voice/test
