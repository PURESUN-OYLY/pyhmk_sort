import os
import shutil
from multiprocessing import Process
import heapq
# from concurrent.futures import ThreadPoolExecutor, wait, ALL_COMPLETED

# Get how many thread can be use
CPU_CORES = os.cpu_count() or 4
MAX_NUM_CNT = 5000
FILE_INPUT = "random_numbers.txt"
FILE_OUTPUT = "sorted_numbers.txt"
TMP_FILE_PATH = "tmp"

print(f"Used CPU Cores:{CPU_CORES}")
print(f"Max Number Count:{MAX_NUM_CNT}")
print(f"Input File:{FILE_INPUT}")
print(f"Output File:{FILE_OUTPUT}")
print(f"Tmp File Path:{os.path.join(os.getcwd(), TMP_FILE_PATH)}")

# check tmp file path exists
if not os.path.exists(os.path.join(os.getcwd(), TMP_FILE_PATH)):
    os.makedirs(os.path.join(os.getcwd(), TMP_FILE_PATH))
else:
    shutil.rmtree(os.path.join(os.getcwd(), TMP_FILE_PATH))
    os.makedirs(os.path.join(os.getcwd(), TMP_FILE_PATH))

def sort_and_save_chunk(chunk, temp_filename):
    chunk.sort()

    with open(temp_filename, 'w', encoding='utf-8') as f:
        for num in chunk:
            f.write(f"{num}\n")

    print(f"Sorted and saved chunk to {temp_filename}")


# split numbers into chunks
numbers = []
cnt = 0
tmp_id = 0

with open(FILE_INPUT, 'r', encoding='utf-8') as f:
    # read all lines one by one line
    while True:
        line = f.readline()
        if not line:
            break
        
        line = line.strip()
        if line:
            numbers.append(int(line))
        cnt += 1

        if cnt >= MAX_NUM_CNT:
            # new progress for sort and save chunk
            # sort_and_save_chunk(numbers, os.path.join(os.getcwd(), TMP_FILE_PATH, f"tmp_{tmp_id}.txt"))
            p = Process(target = sort_and_save_chunk, args = (numbers, os.path.join(os.getcwd(), TMP_FILE_PATH, f"tmp_{tmp_id}.txt")))
            p.start()
            p.join()
            
            tmp_id += 1

            cnt = 0
            numbers.clear()
    
    # save last file
    sort_and_save_chunk(numbers, os.path.join(os.getcwd(), TMP_FILE_PATH, f"tmp_{tmp_id}.txt"))

        
# get all temp files
temp_files_name = os.listdir(os.path.join(os.getcwd(), TMP_FILE_PATH))
temp_files_lst = [os.path.join(os.getcwd(), TMP_FILE_PATH, f) for f in temp_files_name]
print(temp_files_lst)

# open all temp files in a list
temp_files = [open(f, 'r', encoding='utf-8') for f in temp_files_lst]
# print(temp_files)

heap = []

for idx, f in enumerate(temp_files):
    line = f.readline()
    if line:
        num = int(line.strip())
        heapq.heappush(heap, (num, idx))

with open("final_sorted.txt", "w") as out:
    while heap:
        min_num, file_idx = heapq.heappop(heap)
        
        out.write(f"{min_num}\n")

        f = temp_files[file_idx]
        next_line = f.readline()
        
        if next_line:
            next_num = int(next_line.strip())
            heapq.heappush(heap, (next_num, file_idx))

for f in temp_files:
    f.close()

# remove temp files
shutil.rmtree(os.path.join(os.getcwd(), TMP_FILE_PATH))