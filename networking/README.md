# Java TCP 주소 조회

Java 소켓 실습에서 작성한 `DNS_Server.java`와 `DNS_Client.java`를 정리했습니다. 서버는 이 컴퓨터의 127.0.0.1, TCP 9999번 포트에서 클라이언트 한 대의 연결만 받습니다. 저장된 도메인과 IP를 두 개의 해시맵으로 조회하며 외부 DNS 요청은 보내지 않습니다.

## 실행

JDK 21에서 확인했습니다. 이 폴더에서 터미널을 열고 다음 명령으로 컴파일한 뒤 서버를 시작해 주세요.

```shell
javac -encoding UTF-8 DNS_Server.java DNS_Client.java
java DNS_Server
```

같은 폴더에서 두 번째 터미널을 열고 `java DNS_Client`를 실행해 주세요.

| 클라이언트 입력 | 응답 |
| --- | --- |
| `N: www.example.test` | `192.0.2.1` |
| `R: 192.0.2.1` | `www.example.test` |
| `N: missing.test` | `Not Found` |
| `hello` | 잘못된 값을 입력하셨습니다. |
| `bye` | 연결과 서버 종료 |

원래 실습의 실제 사이트 주소를 예시 주소로 바꾸고 소켓의 문자 인코딩을 UTF-8로 통일했습니다. PC 안에서만 테스트할 수 있도록 서버 주소를 루프백으로 제한했습니다.
