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

//----------------
int arr[]=new int[10];

if (int i=0;i<3;i++)
        {
            for(int j=0;j<3;j++)
        {
            System.out.print(arr[i][j]+" ");
        }
            System.out.println();
        }
yh[][]=new int[n][];
for (int i=0;i<n;i++){
    yh[i]=new int[i+1];
    yh[i][0]=1;
    yh[i][i]=1;
    if)(i>2){
        for(int j=1;j<i;j++){
            yh[i][j]=yh[i-1][j-1]+yh[i-1][j];

        }
    }
}
