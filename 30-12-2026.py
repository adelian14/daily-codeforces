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
    a.sort()
    a.append(1<<30)

    st = []
    ans = 0

    for x in a:
        while st and st[-1][0] < x:
            y,cnt = st.pop()

            if cnt == 1:
                continue

            cnt-=1
            ans+=cnt
            y+=y & -y

            if st and st[-1][0] == y:
                st[-1][1]+=cnt
            else:
                st.append([y,cnt])

        if st and st[-1][0] == x:
            st[-1][1]+=1
        else:
            st.append([x,1])

    cnt = st[-1][1]-1
    ans+=cnt*(cnt-1)//2
    print(ans)
    