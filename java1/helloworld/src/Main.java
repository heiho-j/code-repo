public class Main {
    private static Object systemObj;  // 重命名为 systemObj

    public static void main(String[] args) {
        java.lang.System.out.println("Hello!");  // 显式使用标准库 System
        for (int i = 1; i <= 5; i++) {
            java.lang.System.out.println("i = " + i);
        }
    }

    public static void setSystem(Object system) {
        systemObj = system;  // 同步修改 setter 方法
    }
}