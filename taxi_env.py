import numpy as np
import random

class TaxiEnv:
    def __init__(self):
        self.size = 6
        self.locs = [(0,0),(0,4),(4,0),(4,3),(5,5)]
        self.action_n = 6

        self.blocks = {
            (2,2),(2,3),(3,2),(3,3),(1,4)
        }

        self.state_n = self.size*self.size * (len(self.locs)+1) * len(self.locs)

    def encode(self, tx, ty, p, dest):
        return (ty*self.size + tx)*6*5 + p*5 + dest

    def decode(self, s):
        dest = s % 5
        s //= 5
        p = s % 6
        s //= 6
        ty, tx = divmod(s, self.size)
        return tx, ty, p, dest

    def reset(self):
        allpos = [(x,y) for y in range(self.size) for x in range(self.size)
                  if (x,y) not in self.blocks]
        self.tx,self.ty = random.choice(allpos)
        self.p = random.randrange(5)
        self.dest = random.randrange(5)
        while self.dest == self.p:
            self.dest = random.randrange(5)
        return self.encode(self.tx,self.ty,self.p,self.dest)

    def get_valid_actions(self):
        valid = [1,1,1,1,0,0]

        if self.ty >= self.size-1: valid[0] = 0
        if self.ty <= 0: valid[1] = 0
        if self.tx >= self.size-1: valid[2] = 0
        if self.tx <= 0: valid[3] = 0

        moves = [(self.tx,self.ty+1),(self.tx,self.ty-1),
                 (self.tx+1,self.ty),(self.tx-1,self.ty)]
        for i,(mx,my) in enumerate(moves):
            if 0 <= mx < self.size and 0 <= my < self.size:
                if (mx,my) in self.blocks:
                    valid[i] = 0

        if self.p < 5:
            if self.locs[self.p] == (self.tx,self.ty):
                valid[4] = 1

        if self.p == 5:
            if self.locs[self.dest] == (self.tx,self.ty):
                valid[5] = 1

        return np.array(valid)

    def step(self,a):
        if not self.get_valid_actions()[a]:
            return self.encode(self.tx,self.ty,self.p,self.dest), -10, False, {}

        reward = -1
        done = False

        if a == 0: self.ty += 1
        elif a == 1: self.ty -= 1
        elif a == 2: self.tx += 1
        elif a == 3: self.tx -= 1
        elif a == 4:
            self.p = 5
            reward = +10
        elif a == 5:
            reward = +20
            done = True

        return self.encode(self.tx,self.ty,self.p,self.dest), reward, done, {}
