using System;
//using=import keyword(like include in c++)
//System=contain the built-in libraries like console ,math etc
//without this first line the console statement would not work

class Program {
     //class= container 
    //program=name of the program(u can name it anything)
    static void Main() {
        //static= no need to create object
         //void =return nothing
         //Main=starting point 
        Console.WriteLine("Hello from C#!");
        //console=class for input output on screen
         //writeline=print the text and move to next line 
        //write=print taxt and atay at the same line
        //readline=this is use for user input
         
        console.Write("Enter ur name");
        string name =Console.Readline(); //string name = variable string which contain the text file

        console.WriteLine("Hello" + name +"!");
    }
}