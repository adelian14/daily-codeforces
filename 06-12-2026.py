import os

class TestcaseHelper:
    def __init__(self):
        self.local_env = True
        self.input_lines = None
        self.current_index = -1
        testcases_path = '_codeforces_testcases.txt'
        if os.path.exists(testcases_path):
            with open(testcases_path,"r") as f:
                s = f.read()
            self.input_lines = s.split('\n')
        else:
            self.local_env = False
    
    def read_line(self):
        if self.local_env:
            self.current_index+=1
            return self.input_lines[self.current_index]
        return input()
    
    def read_int(self):
        return int(self.read_line())
    
    def read_float(self):
        return float(self.read_line())
    
    def read_ints(self):
        line = self.read_line()
        return [int(x) for x in line.split()]
    
    def read_floats(self):
        line = self.read_line()
        return [float(x) for x in line.split()]
    
    def read_strs(self, sep = ' '):
        line = self.read_line()
        return [x for x in line.split(sep=sep)]
    
    def print_arr(self, arr):
        print(' '.join([str(x) for x in arr]))
                
helper = TestcaseHelper()

t = helper.read_int()
for _ in range(t):
    n = helper.read_int()
    a = helper.read_ints()
    def pal(arr):
        i=0
        j=len(arr)-1
        while i < j:
            if arr[i]!=arr[j]:
                return 0
            i+=1
            j-=1
        return 1
    def solve(b,x):
        arr = [num for num in b if num!=x]
        if pal(arr):
            return 1
        return 0
    if pal(a):
        print("yes")
        continue
    i,j = 0,n-1
    ans="no"
    while i < j:
        if a[i]!=a[j]:
            if solve(a,a[i]) or solve(a,a[j]):
                ans = "yes"
            break
        i+=1
        j-=1
    print(ans)
    
    
    
    