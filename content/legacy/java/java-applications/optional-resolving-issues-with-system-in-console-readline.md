Occasionally, we get reports of students who are having difficulty retrieving information from their inputs, specifically when the students are using Windows machines. (We have not had reports of Macs having these issues, but it is possible this issue might appear on an Apple computer)

## The Issue

When attempting to run a simple app such as this one:

favorites/FavoriteColor.java

``` prettyprint
import java.io.Console;

public class FavoriteColor {
  public static void main(String[] args) {
    Console myConsole = System.console();

    System.out.println("What is your favorite color?");
    String favoriteColor = myConsole.readLine();
  }
}
```

You receive the error message that the `Console` object is `null` or that a `null object` is returned. Your application does not work as a result, as you cannot retrieve any inputs from your user.

### Why does this happen?

It seems that this issue does not always appear on Windows, but may appear on your machine depending on the specific context of your development environment. Without going into too many details, `Console` only tends to work correctly if it has the correct user permissions and is correctly initialized by the command line.

Because the Windows command line is implemented differently than on POSIX/UNIX derived operating systems (Apple Mac OS and all Linux flavors primarily), it *can* happen that the console is not initialized the way Java requires in order to retrieve information from your user. This is system-dependent and not an issue with *all* Windows machines.

### Solutions

Here are some steps you can take to work through this issue.

1.  Use Windows command line or Windows PowerShell instead of 3rd party command line tools like Git Bash.
2.  Make sure you are running your command line tool as an administrator. (Right-click your command line tool on Windows before launching it, and select *Run as administrator*).
3.  Implement a different route toward retrieving information from your user. There are three ways to retrieve information from your user. Here are two alternatives.

#### Scanner

Here is the above code using a different input method called `Scanner`:

favorites/App.java

``` prettyprint
import java.util.Scanner;

public class App {
  public static void main(String[] args) {
    System.out.println("What is your favorite color?");
    Scanner scanIn = new Scanner(System.in);
    String inputString = scanIn.nextLine();

    scanIn.close();
    System.out.println("Color entered: " + inputString);
  }
}
```

***Note:** Inputs and outputs that are longer than one line can be truncated with `Scanner`, which is why `Console` is the preferred method we want you to master first.*

#### Input Stream Reader

Here is yet another method, an Input Stream Reader, but it is more complex as it requires us to do error handling. If you'd like to dig in further, start by reading [this thread](https://stackoverflow.com/questions/17637032/bufferedreader-vs-console-vs-scanner) on the differences between `Console`, `Scanner` and `InputStreamReader`.

favorites/App.java

``` prettyprint
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class App {
  public static void main(String[] args) {
    System.out.println("What is your favorite color?");
    try{
      BufferedReader bufferedReader = new BufferedReader(new InputStreamReader(System.in));
      String inputString = bufferedReader.readLine();

      System.out.println("Color entered : " + inputString);
    }
    catch(IOException e)
    {
      e.printStackTrace();
    }
  }
}
```

For now, ignore the additional `try/catch` block and the exception. We'll cover this later.

If you are still struggling to retrieve input from your user via the console, please check in with your teacher as soon as possible.
