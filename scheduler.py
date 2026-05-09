import sys
from queue import PriorityQueue

class Process:
    def __init__(self, name, priority, arrival, total, block_interval):
        self.name = name
        self.priority = priority
        self.arrival = arrival
        self.total_time = total
        self.remaining_time = total
        self.block_interval = block_interval
        self.time_since_block = 0
        self.unblock_time = 0
        self.finish_time = None

    def __lt__(self, other):
        return self.priority > other.priority  #higher priority first

def read_jobs(filename):
    processes = []

    with open(filename) as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue

            name, p, a, t, b = line.split()
            processes.append(Process(name, int(p), int(a), int(t), int(b)))

    return processes

def scheduler(filename, time_slice, block_duration):
    processes = read_jobs(filename)

    arrivalQ = PriorityQueue()
    readyQ = PriorityQueue()
    blockedQ = PriorityQueue()

    #load arrival queue
    for p in processes:
        arrivalQ.put((p.arrival, p))

    time = 0
    finished = 0

    print(f"timeSlice: {time_slice}\tblockDuration: {block_duration}")

    while finished < len(processes):

        #move arrivals ready
        while not arrivalQ.empty() and arrivalQ.queue[0][0] <= time:
            _, p = arrivalQ.get()
            readyQ.put(p)

        #move unblocked ready
        while not blockedQ.empty() and blockedQ.queue[0][0] <= time:
            _, p = blockedQ.get()
            readyQ.put(p)

        #if nothing ready idle
        if readyQ.empty():
            idle_start = time

            #advance time until something happens
            while (readyQ.empty() and (not arrivalQ.empty() or not blockedQ.empty())):
                time += 1

                #move arrivals
                while not arrivalQ.empty() and arrivalQ.queue[0][0] <= time:
                    _, p = arrivalQ.get()
                    readyQ.put(p)

                #move unblocked
                while not blockedQ.empty() and blockedQ.queue[0][0] <= time:
                    _, p = blockedQ.get()
                    readyQ.put(p)

            idle_duration = time - idle_start
            print(f"{idle_start}\t(idle)\t{idle_duration}\tI")
            continue
        current = readyQ.get()
        start = time

        run_time = min(time_slice,current.remaining_time,current.block_interval - current.time_since_block)
        current.remaining_time -= run_time
        current.time_since_block += run_time
        time += run_time

        #decide outcome
        if current.remaining_time == 0:
            status = "T"
            current.finish_time = time
            finished += 1

        elif current.time_since_block == current.block_interval:
            status = "B"
            current.unblock_time = time + block_duration
            current.time_since_block = 0
            blockedQ.put((current.unblock_time, current))

        else:
            status = "P"
            readyQ.put(current)

        print(f"{start}\t{current.name}\t{run_time}\t{status}")

    #average turnaround time
    avg = sum(p.finish_time - p.arrival for p in processes) / len(processes)
    print(f"Average turnaround time: {avg}")

if __name__ == "__main__":
    filename = sys.argv[1]
    time_slice = int(sys.argv[2])
    block_duration = int(sys.argv[3])

    scheduler(filename, time_slice, block_duration)