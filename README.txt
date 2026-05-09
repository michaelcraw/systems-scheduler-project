Michael Crawford
No partner
Assignment: round robin scheduler with priorities.

This program is a preemptive round robin scheduling algorithm with prorities in python.
It simulates CPU scheduling.

What works:
-reads command line arguements
-reads and parses the job list file
-uses a process class to store process data
-uses three PriorityQueues (Arrival, Ready, Blocked)
-moves processes correcttly between queues 
- selects processes based on priority and round robin
- handles preemption, blocking, and termination
-groups idle time into single intervals
-calculates avergae turnaround time.

Test runs:

***Run1: python3 scheduler.py joblist1.txt 10 20 ***

timeSlice: 10	blockDuration: 20
0	A	10	P
10	B	10	P
20	B	10	B
30	C	10	P
40	C	10	P
50	B	10	P
60	B	10	B
70	C	10	P
80	C	10	P
90	B	10	T
100	C	5	B
105	A	10	P
115	A	5	B
120	(IDLE)	5	I
125	C	10	P
135	C	10	P
145	C	10	P
155	C	10	P
165	C	5	T
170	A	10	P
180	A	10	P
190	A	5	B
195	(IDLE)	20	I
215	A	10	P
225	A	10	P
235	A	5	B
240	(IDLE)	20	I
260	A	10	P
270	A	10	P
280	A	5	T
Average turnaround time: 184.0



***Run2: python3 scheduler.py joblist1.txt 10 50 ***

timeSlice: 10	blockDuration: 50
0	A	10	P
10	B	10	P
20	B	10	B
30	C	10	P
40	C	10	P
50	C	10	P
60	C	10	P
70	C	5	B
75	A	10	P
85	B	10	P
95	B	10	B
105	A	5	B
110	(IDLE)	15	I
125	C	10	P
135	C	10	P
145	C	10	P
155	B	10	T
165	C	10	P
175	C	5	T
180	A	10	P
190	A	10	P
200	A	5	B
205	(IDLE)	50	I
255	A	10	P
265	A	10	P
275	A	5	B
280	(IDLE)	50	I
330	A	10	P
340	A	10	P
350	A	5	T
Average turnaround time: 232.33333333333334


***Run3: python3 scheduler.py my_joblist.txt 10 20 ***


timeSlice: 10	blockDuration: 20
0	P1	10	B
10	P2	10	B
20	P3	10	B
30	P1	10	B
40	P2	10	B
50	P3	10	B
60	P1	10	B
70	P2	10	B
80	P3	10	B
90	P1	10	T
100	P2	10	T
110	P3	10	T
Average turnaround time: 110.0


Custom job list:

P1 3 0 40 10
P2 3 0 40 10
P3 3 0 40 10