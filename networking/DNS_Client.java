import java.io.*;
import static java.nio.charset.StandardCharsets.UTF_8;
import java.net.Socket;
import java.util.Scanner;

public class DNS_Client {
    public static void main(String[] args) {
        BufferedReader in = null;
        BufferedWriter out = null;
        Socket socket = null;
        Scanner scanner = new Scanner(System.in);
        try{
            socket = new Socket("127.0.0.1", 9999);
            in = new BufferedReader(new InputStreamReader(socket.getInputStream(), UTF_8));
            out = new BufferedWriter(new OutputStreamWriter(socket.getOutputStream(), UTF_8));
            while (true){
                System.out.print("N: domain, R: IP\n>>>");
                if (!scanner.hasNextLine()) break;
                String outputMessage = scanner.nextLine();
                if (outputMessage.equalsIgnoreCase("bye")){
                    out.write(outputMessage + "\n");
                    out.flush();
                    break;
                }
                out.write(outputMessage + "\n");
                out.flush();
                String inputMessage = in.readLine();
                if (inputMessage == null) break;
                System.out.println(inputMessage);
            }
        }catch(IOException e){
            System.out.println(e.getMessage());
        }finally{
            try{
                scanner.close();
                if(socket !=null) socket.close(); //클라이언트 socket 닫기
            }catch(IOException e){
                System.out.println("서버와 채팅 중 오류가 발생했습니다.");
            }
        }
    }
}
