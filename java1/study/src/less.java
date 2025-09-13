package less;

public class Less1 {
    String student;
    int age;
    double gpa;
    public Less1(String student, int age, double gpa) {
        this.student = student;
        this.age = age;
        this.gpa = gpa;
    }
    public void printInfo() {
        System.out.println("Student: " + student);
        System.out.println("Age: " + age);
        System.out.println("GPA: " + gpa);}
}


public class CourseManage{
    public static void main(String[] args) {
        Less1 Java = new Less1("John", 18, 3.5);
        Less1 Python = new Less1("Raye", 14, 3.5);

        Java.printInfo();
        Python.printInfo();
    }
}

int main() {
    CourseManage();
    return 0;
}

import java.util.Scanner;
class work1{
    public static void main(String[] args) {
        int m,n;
        Scanner in = new scanner(System.in);
        System.out.print("Enter the value of m: ");
        m = in.nextInt();
        System.out.print("Enter the value of n: ");
        n = in.nextInt();
        if(m=n){
            System.out.print(1);
        }
        in.close();
    }
}