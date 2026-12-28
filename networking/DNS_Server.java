import java.io.*;
import static java.nio.charset.StandardCharsets.UTF_8;
import java.net.*;
import java.util.*;

public class DNS_Server {
    public static String DNS_control(String request){
        String res = "";
        Map<String, String> IP_map = new HashMap<String,String>(); //(domain to IP)
        IP_map.put("www.example.test", "192.0.2.1");
        IP_map.put( "mail.example.test", "192.0.2.2");
        IP_map.put("video.example.test", "192.0.2.3");

        Map<String,String> domain_map = new HashMap<String,String>(); //(IP to domain)
        domain_map.put("192.0.2.1", "www.example.test");
        domain_map.put("192.0.2.2", "mail.example.test");
        domain_map.put("192.0.2.3", "video.example.test");
        StringTokenizer st = new StringTokenizer(request, " ");
        if(st.countTokens() != 2){
            res = "잘못된 값을 입력하셨습니다.";
        }
        else{
            String act = st.nextToken();
            String number = st.nextToken();
            System.out.println("act:"+act);
            System.out.println("number"+number);
            switch (act) {
                case "R:": //IP받음
                    res = domain_map.get(number); //domain 가져오기
                    break;
                case "N:": //domain 받음
                    res = IP_map.get(number); // IP 가져오기
                    break;
                 default:
                    res= null;
                    break;
            }
        }
        return res;
    }

    public static void main(String[] args) {
        BufferedReader in = null;
        BufferedWriter out = null;
        ServerSocket listener = null;
        Socket socket = null;

        try{
            listener = new ServerSocket(9999, 1, InetAddress.getByName("127.0.0.1")); //서버 socket 생성
            System.out.println("연결을 기다리고 있습니다.....");
            socket = listener.accept(); //클라이언트로부터 연결 요청 대기
            System.out.println("연결되었습니다.");
            in = new BufferedReader(new InputStreamReader(socket.getInputStream(), UTF_8));
            out = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream(), UTF_8));
            while(true){
                String inputMessage = in.readLine();
                if(inputMessage == null || inputMessage.equalsIgnoreCase("bye")){
                    System.out.println("클라이언트에서 연결을 종료하였습니다.");
                    break; //"bye"를 받으면 연결 종료
                }
                if (inputMessage == null) break;
                System.out.println(inputMessage);// 받은 메시지를 화면에 출력
                String res=DNS_control(inputMessage);
                if (res==null) res= "Not Found";
                out.write(res + "\n");// 보내자
                out.flush();
            }
        }catch(IOException e){
            System.out.println(e.getMessage());
        }finally{
            try{
                if(socket != null) socket.close();// 통신용 socket 닫기
                if(listener != null) listener.close(); // 서버 socket 닫기
            }catch(IOException e){
                System.out.println("클라이언트와 채팅 중 오류가 발생했습니다.");
            }
        }
    }
}
