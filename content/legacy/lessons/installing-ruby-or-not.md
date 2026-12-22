You've been getting pretty good at JavaScript, and now it's time to learn a new language: Ruby. Don't be scared! Ruby shares many similarities to JavaScript, and while you might struggle a little with the different syntax and the way it approaches objects, I think you'll grow to appreciate its clean design, especially its object model. Let's get started!

As you follow along these lessons for your homework, you might want to try typing some Ruby yourself. Unlike JavaScript, which runs in your browser, Ruby must be installed specially on your computer. You know how when you pull up the JavaScript console in your browser, you have a place where you can type JavaScript and find out how it is evaluated? This is called a **REPL**, for *Read, Evaluate, Print, Loop* - it *reads* in the code you type, *evalutes* it through the JavaScript interpreter, *prints* out the result, and *loops* back to the beginning, waiting for you to type something else.

If you want to skip the hassle of setting up Ruby on your computer for the moment, you can just use an online Ruby REPL for now. The one at [repl.it](http://repl.it/languages/Ruby) is pretty good.

But it actually isn't that bad to get Ruby going on your machine. Here are instructions for getting Ruby running on your computer, depending on the type of system you have:

### Mac

Open your Applications folder, open the Utilities folder, and then open the Terminal app. You'll be greeted with a prompt that looks something like this:

    Last login: Mon Nov 12 13:54:58 on ttys004
    michael:~ michael$

The program that's running is called a *shell*. It allows you to run other programs on your computer. This particular shell is called **Bash**. The `michael:~ michael$` bit is called your *prompt*. I'll abbreviate it to:

      

Whenever I say to type something at your terminal, I mean to type it at this prompt.

Macs come with Ruby pre-installed (it's an old version, but it suits our purposes for now). To start a Ruby REPL, just type:

      irb

IRB stands for **interactive Ruby shell**, or **IRB**. Now, you have a new prompt that looks something like:

    1.8.7-p358 :001 >

I'll abbreviate this prompt to:

``` prettyprint

  
```

To exit IRB, type:

``` prettyprint

  exit
```

### Windows

Click Start, All Programs, Accessories, and then Command Prompt. You'll be greeted with a prompt that looks something like this:

    Microsoft Windows [Version 6.1.7601]
    Copyright (c) 2009 Microsoft Corporation.  All rights reserved.

    C:\Users\michael>

The program that's running is called a *shell*. It allows you to run other programs on your computer. This particular shell is called the **Windows Shell**. The `C:\Users\michael>` bit is called your *prompt*. Since most Rubyists use Macs, I'll use the prompt that Mac users see and abbreviate it to:

      

To get Ruby set up on your computer, download and run [RubyInstaller](http://rubyinstaller.org/downloads/). Choose the one that says *Ruby 2.0.0-p247*; if the *p247* bit is a different number, that's okay. When you're installing, check *Add Ruby executables to your PATH*.

If you already have your command line running, quit and re-open it.

To start a Ruby REPL, just type:

      irb

IRB stands for **interactive Ruby shell**, or **IRB**. Now, you have a new prompt that looks something like:

    2.0.0-p247 :001 >

I'll abbreviate this prompt to:

``` prettyprint

  
```

To exit IRB, type:

``` prettyprint

  exit
```

## Cheat sheet

Coming soon!
