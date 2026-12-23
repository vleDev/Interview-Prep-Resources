Introduction
-----------------------------------

-Operating systems are the body of software that are responsible for running programs
-Allows programs to share memory, interact with devices, etc. 
-OS does this through virtualization: taking a physical resouce and transforming it into a more general, powerful and easy to use virtual form of itself 
-Why also some ppl refer to an OS as a virtual machine 
-OS also provides some APIs that you can call a typical OS exports a few hundred system calls available to apps 
-Why wwe also say that OS provides a STANDARD LIBRARY to applications 
-OS is also known as a RESOURCE MANAGER because it allows many programs and data to share memory, disks, hardware etc 


Example 1: Running programs concurrently (Virtualizing the CPU) 

Say we have a program called spin() that checks the time and prints out a string every second. 
Out put looks like 
A
A
A
A

Now what if we had 4 instances of the same program running? 
A
B
D
C
A
B
D
C
A
We only have 1 processor so how do we get this output? Because of the operating system. The OS gives an illusion that we are working with a large number of CPUs, when we are actualling using one.
We are virtualizing the CPU, one of the first major concepts of OS. When two programs run at the same time, the POLICY of the OS is what determines the order in which they run. 

Example 2: Virtualizing Memory 
- Memory is just an array of bytes, to read memory one must specify an address to be able to acces the data stored there, to write or update one must also specify the data to be written to the given address 
- Memory is accessed all the time whenever a program is running, a program keeps all of its DS in memory and accessed them through various instructions 

#include <unistd.h>
 #include <stdio.h>
 #include <stdlib.h>
 #include "common.h"

 int
 main(int argc, char *argv[])
 {
   int *p = malloc(sizeof(int)); // a1
   0 assert(p != NULL);
   printf("(%d) address pointed to by p: %p\n",
   getpid(), p); // a2
   *p = 0; // a3
   while (1) {
   Spin(1);
   *p = *p + 1;
   printf("(%d) p: %d\n", getpid(), *p); // a4
   }
  return 0;
 }

- This program allocates some memory (a1) then prints out the address of the memory (a2) puts the number zero into the first slow of the newly allocated memory (a3)
- Loops after delaying for a second and then incremnting the value stored at the address held in p.
- Now, if we were running multiple instances of this program it would seem that each running program has allocated memory at the same address, but updates the value independently from one anoter
[1] 24113
[2] 24114
(24113) address pointed to by p: 0x200000
(24114) address pointed to by p: 0x200000
(24113) p: 1
(24114) p: 1
(24114) p: 2
(24113) p: 2
(24113) p: 3
(24114) p: 3
(24113) p: 4
(24114) p: 4

- What is happening here is virtualizing memory. Each process accesses its own private virtual address space, which the OS maps onto the physical memory of the machine.
- A memory reference within one running program does not affect the address of other processes 

Concurrency: 
-main program creates threads to run functions, with more than one of the mactive at a time 
-Concurrency and multithreading introduces some problems
- When there are many concurrently executing threads within the same meory space, how can we build a correctly working program? 
- What primitives are needed from the OS? What mechanisms would be provided by the hardware? 

Persistence: 
- In system memory data can be easily lost, e.g. during a power outage or system crash memory can be lost 
-We need hardware and software to be able to store data persistently, such storage is critical to any system 
-hardware comes from some I/O device, hard drives, SSD/s
- software comes from file system 
-The file system is part of the OS in charge of managing persistent data, what tecniques are needed to do so correctly? what mechanisms and policies are required to do so with high performance? how is reliability achieved? 

Design Goals: 
- Now we know that the OS takes physical resources and virtualizes them. It handles concurrency issues and it stores files persistently thus making them safe long term 
- To build a system like this we need to come up with some goals with some tradeoffs in mind, finding the right set of trade offs is key to building systems
- some ofthe most basic goals is to build up abstractions in order to make system easy to use 
- we must also prioritie high performance, in other words to minimize the overheads of the OS 
- we must also provide protection between applications, as well as between the OS and applications 
- Isolating processes from one naother is key to protection and underlies much of what an OS should do 
