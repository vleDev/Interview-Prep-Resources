----------------------------------------
The Abstraction: The Process 
------------------------------------------
- Process: a running program 
- Process by itself is like a tool ready to be used, set of instructions, maybe some static data 
- Often times we run more than one program at once, web browsing, gaming, music playing and so forth 

Crux of the problem: How to provide the illusion of many CPUs? Although there are only a few CPUs how can OS provide the illusion of a nearly endless supply of CPUs?
--------------------------------------------


- OS creates the process through virtualization (as we covered in the intro) 
- In order to do this, the OS uses a technique called time sharing, which allows users to run as many concurrent processes as they would like.
- Time sharing allows a rosurce to be used for a little wile by one entity a little by another a so forth. Resources can be shared by many 
-Cost of performance is that each will run more slowly if the CPU must be shared 
- In order to work the OS neeeds low level machinery and high level intelligence 
- We call low level machinery **mechanisms** (low level methods and protocols) 
- Context switches gives the OS the ability to stop running one program and start running another on a given CPU 
- Intelligence for these mechanisms reside in __policies__ . Policies are algos for making some kind of decision within OS Example: given a number of programs that can run on a CPU which program should the OS run? __scheduling__ __policy__ 


Processes
-----------------------------------------------

- To understand what constitutes a process we must understand its __machine__ __state__, what a program can read or update when it is running
- One obvious component of a process's machine state is its __memory__, since processes modify data that sits in memory the memory a process can address is called its address space.
- __Registers__ also form part of the machine state since many instructions explicitly read or update registers
- Special registers include the program counter, sometimes called the instruction pointer tells us which insturction of the program to execute next. Stack and frame pointers track function parameters, local variables and return addresses.

 __ TIP: SEPARATE POLICY AND MECHANISM
In many operating systems, a common design paradigm is to separate
high-level policies from their low-level mechanisms [L+75]. You can
think of the mechanism as providing the answer to a how question about
a system; for example, how does an operating system perform a context
switch? The policy provides the answer to a which question; for example,
which process should the operating system run right now? Separating the
two allows one easily to change policies without having to rethink the
mechanism and is thus a form of modularity, a general software design
principle. __ 

Process API's 
---------------------------------------
- Here are some common API methods that area available on any modern OS in some form

- Create: method to create new processes. When you type a command into the shell or double click on an app icon, OS is invoked to create a new process to run the program you have indicated

- Destroy: Interface to halt a runaway process, or close them in general. Most processes exit by themselves when complete but we need a way to halt them if they do not

- Wait: sometimes it is useful to wait for a process to stop running, some kind of waiting interface is often provided

- Miscellaneous Control: Other than killing or waiting for a process sometimes other controls are possible like suspending and resuming

- Status: to get some status information about a process as well such as how long it has run for or what state it is in

Process Creation
----------------------------------------------
- How does an OS get a program up and running?
